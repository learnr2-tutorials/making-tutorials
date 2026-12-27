#!/usr/bin/env python3
"""Run a tutorial's steps for real and save what they print as answers.

    python3 run_steps.py TUTORIAL [LABEL]

Reads ~/.check/TUTORIAL.run. With LABEL, resumes after the last block with that
label. Run it on the machine where the tutorials run. Needs Python 3 and tmux.

A block is a line "@@ LABEL KIND" and then its body. LABEL is the question's
chunk label, or "-" to run the block without saving an answer. For example:

    @@ files-3 b
    mkdir -p data
    ls
    @@ files-4 r
    show_file(".gitignore")

KIND is one of:

    b...    bash, in a terminal that stays open (b, b2, ... are separate)
    r...    R, in a terminal that stays open (uses arf if installed, else R)
    tui     a full-screen program, in terminal b
    x       bash, output only, without the commands
    agent   a prompt for the AI agent the tutorial uses. Set CHECK_AGENT to its
            command. The prompt is added as the last argument.
    page    a picture of a web page: URL [WIDTH HEIGHT [JAVASCRIPT]]
    img     an existing picture: its path
    voice   a computer-voice recording of the body
    text    the body itself
    kill    close every terminal (stops the tmux server)

Lines in a b or r block may start with one of:

    !tN CMD       wait up to N seconds for CMD to finish (default 120)
    !cN CMD       press Ctrl-C after N seconds
    !pN CMD       press Enter after N seconds
    !sN:KEY CMD   press KEY after N seconds

In a tui block, "!k KEY" presses a key and any other line is typed and entered.

Pictures and recordings need ffmpeg, voice needs espeak-ng, and page needs
playwright (see page_shot.py). Every email address in an answer is replaced by
your-name@example.com. Answers go to ~/.cache/R/learnr2/_check/TUTORIAL.json,
inside the folder that learnr2 serves, so the tutorial's own page can fetch them
from /_check/TUTORIAL.json. A log goes to ~/.check/out-TUTORIAL.txt.
"""
import base64
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time

HOME = os.path.expanduser("~")
CHECK = os.path.join(HOME, ".check")
ANSWERS = os.path.join(HOME, ".cache/R/learnr2/_check")
HERE = os.path.dirname(os.path.abspath(__file__))
START_FOLDERS = ["/workspaces/{}", "/workspaces/codespace-starter", HOME]

# git@github.com and noreply addresses are not anyone's own
EMAIL = re.compile(r"\b(?!git@|noreply@)[\w.+-]+@(?!users\.noreply\.)[\w-]+(?:\.[\w-]+)+")
PROMPT = {
    "b": re.compile(r"(^|\s)\S* ?[$#] ?$"),
    "r": re.compile(r"^(\S )?(R [\d.]+)?> ?$"),
}


def run(*args, **kwargs):
    return subprocess.run(args, capture_output=True, text=True, **kwargs)


# --- Terminals, held open in tmux --------------------------------------------


def tmux(*args):
    return run("tmux", *args).stdout


def target(terminal):
    return f"={terminal}:"


def press(terminal, *keys):
    tmux("send-keys", "-t", target(terminal), *keys)


def type_line(terminal, line, pause=0.1):
    press(terminal, "-l", "--", line)
    time.sleep(pause)
    press(terminal, "Enter")


def screen(terminal):
    return tmux("capture-pane", "-pJ", "-t", target(terminal))


def transcript(terminal):
    text = tmux("capture-pane", "-pJ", "-S", "-", "-t", target(terminal))
    lines = text.strip("\n").rstrip().split("\n")
    return "\n".join(line.rstrip() for line in lines)


def clear(terminal):
    press(terminal, "C-l")
    time.sleep(0.3)
    tmux("clear-history", "-t", target(terminal))


def wait_for_prompt(terminal, limit=240):
    """Wait until the last line is a prompt and the screen has stopped changing."""
    start, last, same = time.time(), None, 0
    while time.time() - start < limit:
        time.sleep(0.25)
        now = screen(terminal).rstrip()
        if PROMPT[terminal[0]].search(now.split("\n")[-1]) and now == last:
            same += 1
            if same >= 2:
                return True
        else:
            same = 0
        last = now
    return False


def wait_until_quiet(terminal, quiet=7, limit=600):
    start = changed = time.time()
    last = None
    while time.time() - start < limit:
        time.sleep(0.5)
        now = screen(terminal)
        if now != last:
            last, changed = now, time.time()
        elif time.time() - changed > quiet:
            return True
    return False


def open_terminal(terminal, tutorial):
    if run("tmux", "has-session", "-t", f"={terminal}").returncode == 0:
        return
    folders = [folder.format(tutorial) for folder in START_FOLDERS]
    folder = next(f for f in folders if os.path.isdir(f))
    program = "/bin/bash" if terminal[0] == "b" else shutil.which("arf") or "R --quiet"
    tmux("new-session", "-d", "-s", terminal, "-e", "VSCODE_IPC_HOOK_CLI=",
         "-x", "140", "-y", "50", "-c", folder, program)
    tmux("set-option", "-t", target(terminal), "history-limit", "20000")
    wait_for_prompt(terminal, 30)


def current_folder():
    return tmux("display-message", "-p", "-t", target("b"), "#{pane_current_path}").strip() or HOME


def send(terminal, line, log):
    """Type one line of a b or r block, obeying its ! prefix, and wait."""
    limit, after, key = 120, None, None
    match = re.match(r"!([tcp])(\d+) (.*)|!s(\d+):(\S+) (.*)", line)
    if match and match[1]:
        seconds, line = int(match[2]), match[3]
        if match[1] == "t":
            limit = seconds
        elif match[1] == "c":
            after, key = seconds, "C-c"
        else:
            after, key, limit = seconds, "Enter", 600
    elif match:
        after, key, line = int(match[4]), match[5], match[6]
    type_line(terminal, line)
    time.sleep(0.2)
    if key:
        time.sleep(after)
        press(terminal, key)
        time.sleep(1)
    if not wait_for_prompt(terminal, limit):
        log(f"TIMEOUT in {terminal}: {line}")


# --- Pictures and recordings -------------------------------------------------


def data_url(path, mime):
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()


def picture(path, scratch):
    small = scratch + "picture.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-vf",
                    "scale='min(1100,iw)':-2", "-q:v", "4", small], check=True)
    return {"value": "", "image": data_url(small, "image/jpeg")}


def recording(words, scratch):
    wav, webm = scratch + "voice.wav", scratch + "voice.webm"
    subprocess.run(["espeak-ng", "-v", "en-us", "-s", "150", "-w", wav, words], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1",
                    "-c:a", "libopus", "-b:a", "24k", webm], check=True)
    seconds = run("ffprobe", "-v", "error", "-show_entries", "format=duration",
                  "-of", "csv=p=0", webm).stdout
    return {"value": "", "audio": data_url(webm, "audio/webm;codecs=opus"),
            "seconds": round(float(seconds), 2)}


# --- Blocks ------------------------------------------------------------------


def do_block(kind, body, tutorial, scratch, log):
    """Run one block and return its answer, or None if it has none."""
    if kind[0] in "br":
        open_terminal(kind, tutorial)
        clear(kind)
        for line in filter(None, body.split("\n")):
            send(kind, line, log)
        return {"value": transcript(kind)}
    if kind == "tui":
        open_terminal("b", tutorial)
        tmux("clear-history", "-t", target("b"))
        for line in filter(None, body.split("\n")):
            if line.startswith("!k "):
                press("b", line[3:].strip())
                time.sleep(1)
            else:
                type_line("b", line, pause=0.5)
                time.sleep(3)
                if not wait_until_quiet("b"):
                    log(f"TIMEOUT in tui: {line}")
        return {"value": transcript("b")}
    if kind == "x":
        done = run("bash", "-c", body, cwd=current_folder())
        return {"value": (done.stdout + done.stderr).rstrip()}
    if kind == "agent":
        agent = shlex.split(os.environ.get("CHECK_AGENT", ""))
        if not agent:
            sys.exit("Set CHECK_AGENT to the command of the AI agent the tutorial uses.")
        done = run(*agent, body, cwd=current_folder(), stdin=subprocess.DEVNULL, timeout=900)
        if done.returncode:
            log(f"AGENT FAILED ({done.returncode}): {done.stderr[-3000:]}")
        return {"value": f"> {body}\n\n{done.stdout.rstrip()}"}
    if kind == "page":
        url, *rest = body.split(maxsplit=3)
        shot = scratch + "page.png"
        subprocess.run([sys.executable, os.path.join(HERE, "page_shot.py"), url, shot, *rest],
                       check=True)
        return picture(shot, scratch)
    if kind == "img":
        return picture(body.strip(), scratch)
    if kind == "voice":
        return recording(body, scratch)
    if kind == "text":
        return {"value": body}
    if kind == "kill":
        tmux("kill-server")
        time.sleep(0.5)
        return None
    log(f"UNKNOWN KIND {kind}")
    return None


def main(tutorial, resume_after=None):
    os.makedirs(ANSWERS, exist_ok=True)
    with open(os.path.join(CHECK, tutorial + ".run")) as f:
        parts = re.split(r"^@@ ", f.read(), flags=re.MULTILINE)[1:]
    blocks = []
    for part in parts:
        head, _, body = part.partition("\n")
        label, kind = head.split()[:2]
        blocks.append((label, kind, body.rstrip("\n")))
    if resume_after:
        labels = [label for label, _, _ in blocks]
        if resume_after not in labels:
            sys.exit(f"No block labelled {resume_after}")
        blocks = blocks[len(labels) - labels[::-1].index(resume_after):]

    log_file = open(os.path.join(CHECK, f"out-{tutorial}.txt"),
                    "a" if resume_after else "w", buffering=1)

    def log(text):
        print(text, file=log_file)
        print(text, flush=True)

    saved = os.path.join(ANSWERS, tutorial + ".json")
    answers = {}
    if os.path.exists(saved):
        with open(saved) as f:
            answers = json.load(f)
    for label, kind, body in blocks:
        log(f"===== {label} {kind}")
        answer = do_block(kind, body, tutorial, f"/tmp/{tutorial}-", log)
        if answer is None:
            continue
        answer["value"] = EMAIL.sub("your-name@example.com", answer["value"])
        log(answer["value"][-6000:])
        if label != "-":
            answers[label] = answer
            with open(saved, "w") as f:
                json.dump(answers, f)
    log(f"DONE: {len(answers)} answers")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
