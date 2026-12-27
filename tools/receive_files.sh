#!/bin/bash
# Fetch and decrypt what send_files.sh sent. Run it inside a clone of the same
# repository, on the machine that should have the files.
#
#   receive_files.sh <branch> <key-file> <output-folder>
set -euo pipefail
branch=${1:?branch} key=${2:?key file} out=${3:?output folder}
mkdir -p "$out"
git fetch -q origin "$branch"
rev=$(git rev-parse FETCH_HEAD)
git ls-tree --name-only "$rev" | while read -r f; do
  case $f in *.enc) ;; *) continue ;; esac
  git show "$rev:$f" | openssl enc -d -aes-256-cbc -pbkdf2 -pass "file:$key" \
    -out "$out/$(basename "$f" .enc)"
done
ls -l "$out"
