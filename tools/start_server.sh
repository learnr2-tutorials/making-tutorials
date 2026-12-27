#!/bin/bash
# Start the file drop (port 7447) and the tutorial server (port 7446), both in
# the background, on the machine where the tutorials run.
#
#   start_server.sh <package> <tutorial>
#
# One server serves every tutorial that has been opened. To open another, run
# this again with its name. Messages go to ~/.check/server.txt.
set -euo pipefail
package=${1:?package name}
tutorial=${2:?tutorial name}
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/.check

if ! pgrep -f file_drop.py >/dev/null; then
  nohup python3 "$here/file_drop.py" >/dev/null 2>&1 &
fi

# BROWSER=true: no pop-up. When a server is already running, run_tutorial()
# only renders the tutorial into the folder being served, then ends.
BROWSER=/bin/true nohup Rscript -e \
  "learnr2::run_tutorial(\"$tutorial\", package = \"$package\", open = TRUE)" \
  >> ~/.check/server.txt 2>&1 &
