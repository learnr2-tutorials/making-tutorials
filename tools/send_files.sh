#!/bin/bash
# Encrypt files and push them to a temporary branch, to move them off the
# machine where the tutorials run. receive_files.sh is the other end.
#
#   send_files.sh <owner/repo> <branch> <file>...
#
# The key is in ~/.check/key. Make it with: openssl rand -hex 24
# Never merge the branch, and delete it when the run is over.
set -euo pipefail
repo=${1:?owner/repo} branch=${2:?branch}
shift 2
url=$repo
[[ $repo == */*/* || $repo == /* ]] || url=https://github.com/$repo
key=${KEY:-$HOME/.check/key}
work=${WORK:-$HOME/.check/send}
if [ ! -d "$work/.git" ]; then
  git init -q "$work"
  git -C "$work" remote add origin "$url"
  git -C "$work" checkout -q --orphan "$branch"
fi
for f in "$@"; do
  openssl enc -aes-256-cbc -pbkdf2 -salt -pass "file:$key" \
    -in "$f" -out "$work/$(basename "$f").enc"
done
git -C "$work" add -A
git -C "$work" -c user.name=tutorial-student -c user.email=student@example.com \
  commit -qm "Temporary files, not for merging"
git -C "$work" push -q origin "HEAD:refs/heads/$branch"
echo "sent $# file(s)"
