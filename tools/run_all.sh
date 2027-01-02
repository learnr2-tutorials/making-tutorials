#!/bin/bash
# Work through every tutorial in a package, on the machine where they run.
#
#   run_all.sh prep TUTORIALS [AUTHOR]   write the steps with make_run.py
#   run_all.sh all TUTORIALS             do them, two tutorials at a time
#   run_all.sh publish TUTORIALS         create the repos, push, and publish
#   run_all.sh pages TUTORIALS PACKAGE NAME EMAIL   answer on each page
#   run_all.sh one NAME                  do one tutorial's steps
#
# TUTORIALS is the package's inst/tutorials folder. The first two commands need
# no GitHub sign-in: each repo pushes to a stand-in on this machine. `publish`
# needs `gh` to be signed in, points each repo at GitHub, and finishes the
# tutorial. So the person can sign in at any time before `publish`. Results are
# in ~/.check/progress.txt, and the answer files in ~/.check/answers/. With
# SEND_TO=owner/repo, `pages` also sends each answer file with send_files.sh.
# `publish` and `pages` can run while `all` is still running.
set -uo pipefail
tools=$(cd "$(dirname "$0")" && pwd)
check=~/.check
stand_ins=$check/remotes
names() { for f in "$1"/*/*.qmd; do basename "$f" .qmd; done; }
count() { grep -cE "$1" "$check/std-$2.txt"; }
steps() {
  mkdir -p "/tmp/tmux-$1" "$stand_ins"
  (cd /workspaces && TMUX_TMPDIR=/tmp/tmux-$1 python3 "$tools/run_steps.py" "$@") >> "$check/std-$1.txt" 2>&1
  echo "$(date +%T) $1 $(tail -1 "$check/std-$1.txt") timeouts=$(count TIMEOUT "$1") errors=$(count '^(Error|ERROR|fatal)|Execution halted' "$1")" | tee -a "$check/progress.txt"
}

case ${1:?command} in
prep)
  mkdir -p "$check/full"
  pgrep -f 'http.server 5500' >/dev/null ||
    nohup python3 -m http.server 5500 --directory /workspaces >/dev/null 2>&1 &
  for f in "$2"/*/*.qmd; do
    python3 "$tools/make_run.py" "$f" "${3:-Student}"
    python3 - "$(basename "$f" .qmd)" "$check" "$stand_ins" <<'P'
import re, sys
name, check, stand_ins = sys.argv[1:]
run = open(f"{check}/{name}.run").read()
minutes = f"$(( ($(date +%s) - $(cat ~/.check/start-{name}) + 59) / 60 ))"
later = run.replace("echo " + minutes, f"cat ~/.check/minutes-{name}")
open(f"{check}/full/{name}.run", "w").write(later)
run = re.sub(r"!t90 connect-repo (\S+)",
             rf"git init -q --bare -b main {stand_ins}/\1.git\ngit init -q -b main /workspaces/\1\n"
             rf"cd /workspaces/\1\ngit remote add origin {stand_ins}/\1.git", run)
end = run.rindex("@@ - b", 0, run.index('git commit -q -m "Finish the analysis"'))
run = run[:end] + f"@@ - x\necho {minutes} > ~/.check/minutes-{name}\n\n@@ - kill\n\n"
open(f"{check}/{name}.run", "w").write(run)
P
  done ;;
one) : > "$check/std-$2.txt"; steps "$2" ;;
all) names "$2" | xargs -P2 -n1 bash "$0" one ;;
publish)
  unset GITHUB_TOKEN
  gh auth setup-git
  user=$(gh api user --jq .login)
  # Keep going round while `all` is still working through the others
  while :; do
  waiting=
  for name in $(names "$2"); do
    grep -q " $name DONE" "$check/progress.txt" || { waiting=1; continue; }
    repo=$(sed -n 's/.*cd \/workspaces\///p' "$check/$name.run" | head -1)
    [ -n "$repo" ] || continue   # already published
    cd "/workspaces/$repo" || continue
    # GitHub refuses many new repos in a short time
    made=
    for try in 1 2 3 4 5 6 7 8; do
      gh repo view "$user/$repo" >/dev/null 2>&1 && { echo "$repo: already on GitHub, skipped" | tee -a "$check/progress.txt"; continue 2; }
      gh repo create "$repo" --public >/dev/null 2>>"$check/std-$name.txt" && { made=1; break; }
      echo "$repo: waiting to create it (try $try)"; sleep 300
    done
    [ -n "$made" ] || { echo "$repo: could not be created" | tee -a "$check/progress.txt"; continue; }
    echo "$user/$repo" >> "$check/created.txt"
    git remote set-url origin "https://github.com/$user/$repo.git"
    git push -q -u origin main
    cp "$check/full/$name.run" "$check/$name.run"
    steps "$name" "$(grep -oP '^@@ \K(?!-|summary|your)\S+' "$check/$name.run" | tail -1)"
  done
  [ -n "$waiting" ] || break
  sleep 60
  done ;;
pages)
  mkdir -p "$check/answers"
  # Each tutorial is answered once `all` and `publish` have both finished it
  while :; do
    waiting=
    for name in $(names "$2"); do
      answers=$check/answers/$name-answers.json
      [ -e "$answers" ] && continue
      [ "$(grep -c " $name DONE" "$check/progress.txt")" -ge 2 ] || { waiting=1; continue; }
      url=http://127.0.0.1:7446/$3/$name/
      "$tools/start_server.sh" "$3" "$name"
      for _ in $(seq 90); do curl -sf "$url" | grep data-learnr2-question >/dev/null && break; sleep 2; done
      python3 "$tools/answer_page.py" "$url" ~/.cache/R/learnr2/_check/"$name.json" \
        "$answers" "$4" "$5" 2>&1 | tail -4 | tee -a "$check/progress.txt"
      [ -e "$answers" ] && [ -n "${SEND_TO:-}" ] && "$tools/send_files.sh" "$SEND_TO" answers "$answers"
    done
    [ -n "$waiting" ] || break
    sleep 60
  done ;;
esac
