#!/usr/bin/env python3
"""Turn a tutorial into the list of steps that run_steps.py carries out.

    python3 make_run.py PATH/TO/TUTORIAL.qmd [AUTHOR]

For tutorials that follow guide.md: each exercise has one learnr2::question(),
followed by an answer, and the code goes into one Quarto document. Writes
~/.check/TUTORIAL.run, and the document as it stands after each exercise in
~/.check/states/TUTORIAL/. Then run `run_steps.py TUTORIAL`.

The code is the tutorial's own sample code, added to the document the way each
instruction says ("Start a new chunk", "Replace the line that ..."). So a run
shows that the steps work in order, in one document, with the objects a student
would have. It does not show that the instructions are clear: read them for that.

Pages are read from http://localhost:5500, so first run, in the background:
    python3 -m http.server 5500 --directory /workspaces
Read the file before running it. Anything marked CHECK needs an answer by hand.
"""
import os
import re
import sys

CHECK = os.path.expanduser("~/.check")
CHUNK = re.compile(r"```\{r\}\n#\| label: (\S+)\n#\| echo: false\nlearnr2::question\((.*?)\n\)\n```", re.S)
OPTION = re.compile(r"#\| (label|echo|fig-alt|include|warning|cache|fig-|out-)")
NEW_CHUNK = re.compile(r"(Start|Add|Create|Make) (a|one more|another)( new| second)? chunk")


def questions(text):
    """Each question with its instructions and the answer that follows it."""
    found = []
    for part in re.split(r"(?m)^(?=### Exercise|## )", text):
        here = list(CHUNK.finditer(part))
        for i, match in enumerate(here):
            start = here[i - 1].end() if i else part.find("\n") + 1
            end = here[i + 1].start() if i + 1 < len(here) else len(part)
            after = [s.strip() for s in re.split(r"(?m)^###\s*$", part[match.end():end])]
            after = [s for s in after if s]
            found.append({"label": match[1], "args": match[2], "answer": after[0] if after else "",
                          "prompt": part[start:match.start()].strip()})
    return found


def code_of(answer):
    """The code in an answer: a live chunk, or what show_file() printed."""
    live = re.match(r"```\{r\}\n(.*?)```", answer, re.S)
    if live:
        return "\n".join(x for x in live[1].split("\n") if not OPTION.match(x)).strip("\n")
    shown = re.match(r'```\{\.output\}\nR [\d.]+> show_file\("\w+\.qmd"\)\n(.*?)\nR [\d.]+>', answer, re.S)
    return shown[1].strip("\n") if shown else None


def defined(code):
    return set(re.findall(r"(?m)^([\w.]+) <- ", code))


def uses(code, name):
    return re.search(r'(?<![\w.$"`])' + re.escape(name) + r"(?![\w.]|\s*=[^=])", code)


def replace(chunks, new, later):
    """Put new code in the last chunk, keeping old objects still needed.

    An answer shows only the new code when the instruction replaces one line.
    """
    old = re.split(r"\n(?=(?:set\.seed|[\w.]+ <- |[a-z_.]+\())", chunks[-1])
    elsewhere = set().union(*map(defined, chunks[:-1]))
    candidates = defined(chunks[-1]) - defined(new) - elsewhere
    keep = set()
    for name in candidates:
        for code in [new] + later:
            if uses(code, name):
                keep.add(name)
                break
            if name in defined(code):
                break
    growing = True
    while growing:
        more = {n for p in old if defined(p) & keep for n in candidates - keep if uses(p, n)}
        keep |= more
        growing = bool(more)
    lines = []
    for i, part in enumerate(old):
        if defined(part) & keep:
            if i and old[i - 1].startswith("set.seed"):
                lines.append(old[i - 1].strip())
            lines.append(part.strip())
    return "\n".join(lines) + "\n\n" + new if lines else new


def document(title, author, chunks):
    header = f'---\ntitle: "{title}"\nauthor: "{author}"\nformat: html\n'
    header += "execute:\n  echo: false\n" if chunks else ""
    return header + "---\n" + "".join("\n```{r}\n" + c + "\n```\n" for c in chunks)


def spoken(text):
    text = re.sub(r"\\hat\{?p\}?", "p-hat", text).replace("$R^2$", "R squared").replace("\\$", " dollars ")
    return re.sub(r"[`$*\\{}_]", " ", text).replace("\n", " ")


def main(path, author="Student"):
    with open(path) as f:
        text = f.read()
    name = os.path.splitext(os.path.basename(path))[0]
    title = re.search(r'^title: "?(.*?)"?$', text, re.M)[1]
    repo = re.sub(r"[^a-z0-9]+", "-", re.search(r"Create a repo named `([^`]+)`", text)[1])
    states = os.path.join(CHECK, "states", name)
    os.makedirs(states, exist_ok=True)
    doc = re.search(r"`(\w+)\.qmd`", text)[1]
    out, chunks = [], []

    def add(label, kind, body):
        out.append(f"@@ {label} {kind}\n{body}\n")

    def write(label):
        with open(os.path.join(states, label + ".qmd"), "w") as f:
            f.write(document(title, author, chunks))
        add("-", "x", f"cp ~/.check/states/{name}/{label}.qmd {doc}.qmd")
        add("-", "b", f"!t600 quarto render {doc}.qmd")

    def save(message):
        add("-", "b", f'git add -A\ngit commit -q -m "{message}"\n!t60 git push -q -u origin HEAD')

    add("-", "x", f"date +%s > ~/.check/start-{name}")
    asked = questions(text)
    codes = [code_of(q["answer"]) for q in asked]
    for i, q in enumerate(asked):
        label, prompt, answer, code = q["label"], q["prompt"], q["answer"], codes[i]
        if label.startswith(("your-answers", "student-information")):
            if "minutes" in q["args"]:
                add(label, "x", f"echo $(( ($(date +%s) - $(cat ~/.check/start-{name}) + 59) / 60 ))")
            continue
        if "Create a repo named" in prompt:
            add("-", "b", f"!t90 connect-repo {repo}")
            add("-", "x", "git config user.name tutorial-student\ngit config user.email student@example.com")
        if re.search(r"Create a new file, `\w+\.qmd`", prompt):
            write(label)
        if "Create a `.gitignore`" in prompt:
            add("-", "x", f"printf '{doc}_files\\n\\n' > .gitignore")
            save("Initial commit")
            add("-", "r", "library(learnr2)")
        if re.search(r"Create a `data` directory", prompt):
            add("-", "b", "mkdir data")
        for url in re.findall(r"https://\S+/data/[\w.]+", prompt):
            add("-", "b", f"!t60 curl -sSfL -o data/{os.path.basename(url)} {url}")
        if code is not None:
            if NEW_CHUNK.search(prompt) or not chunks:
                chunks.append(code)
            else:
                chunks[-1] = replace(chunks, code, [c for c in codes[i + 1:] if c])
            write(label)
        message = re.search(r"Commit .*message below.*?```default\n(.*?)\n```", prompt, re.S)
        if message:
            save(message[1])
        in_r = re.search(r"R Terminal, run `([^`]+)`", prompt)
        in_bash = re.search(r"bash Terminal, run `([^`]+)`", prompt)
        if "allow_audio" in q["args"]:
            add(label, "voice", spoken(answer))
        elif "allow_image = TRUE" in q["args"]:
            last = "[...document.querySelectorAll('main img')].pop().scrollIntoView({block: 'center'})"
            add(label, "page", f"http://localhost:5500/{repo}/{doc}.html 1000 800 {last}")
        elif in_r and in_r[1].startswith("?"):
            package = " ".join(re.findall(r"library\((\w+)\)", "\n".join(chunks)))
            loads = "".join(f"library({p});" for p in package.split())
            add(label, "x", "Rscript -e 'suppressPackageStartupMessages({" + loads + "}); "
                f'options(pager = "cat"); {in_r[1]}\' | sed "s/_\\x08//g"')
        elif in_r:
            add(label, "r", in_r[1])
        elif in_bash:
            add(label, "b", in_bash[1])
        elif "GitHub Pages" in prompt:
            add("-", "b", f"!p8 quarto publish gh-pages {doc}.qmd")
            add(label, "x", f"echo https://$(gh api user --jq .login).github.io/{repo}/")
        elif "Commit and push" in prompt and "URL" in prompt:
            save("Finish the analysis")
            add(label, "x", f"echo $(gh repo view --json url --jq .url)/blob/main/{doc}.qmd")
        else:
            add(label, "text", "CHECK")
            print("CHECK", name, label)
    add("-", "kill", "")
    with open(os.path.join(CHECK, name + ".run"), "w") as f:
        f.write("\n".join(out))
    print(f"{name}: {len(asked)} questions")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
