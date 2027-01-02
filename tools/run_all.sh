#!/bin/bash
# batch.sh prep | batch.sh one T | batch.sh all
T=~/mt/tools; C=~/.check; O=~/om/inst/tutorials
case $1 in
prep)
  git -C ~/mt pull -q; mkdir -p $C/full
  pgrep -f 'http.server 5500' >/dev/null || (nohup python3 -m http.server 5500 --directory /workspaces >/dev/null 2>&1 &)
  for f in $O/*/*.qmd; do n=$(basename $f .qmd); python3 $T/make_run.py $f Claude
    cp $C/$n.run $C/full/$n.run
    python3 - $n <<'P'
import sys,os,re
n=sys.argv[1]; C=os.path.expanduser('~/.check/')
s=open(C+'full/'+n+'.run').read()
s=re.sub(r'!t90 connect-repo (\S+)',r'git init -q --bare -b main /tmp/remote/\1.git\ngit init -q -b main /workspaces/\1\ncd /workspaces/\1\ngit remote add origin /tmp/remote/\1.git',s)
i=s.index('git commit -q -m "Finish the analysis"'); i=s.rindex('@@ - b',0,i)
s=s[:i]+f'@@ - x\necho $(( ($(date +%s) - $(cat ~/.check/start-{n}) + 59) / 60 )) > ~/.check/minutes-{n}\n\n@@ - kill\n\n'
open(C+n+'.run','w').write(s)
P
  done;;
one)
  mkdir -p /tmp/tm-$2 /tmp/remote; cd /workspaces
  TMUX_TMPDIR=/tmp/tm-$2 python3 $T/run_steps.py $2 > $C/std-$2.txt 2>&1
  echo "$(date +%T) $2 $(tail -1 $C/std-$2.txt) timeouts=$(grep -c TIMEOUT $C/std-$2.txt) errors=$(grep -cE '^(Error|ERROR|fatal)|Execution halted' $C/std-$2.txt)" >> $C/progress.txt;;
all)
  ls $O | grep -v '^hello-data$' | xargs -P2 -n1 bash $C/batch.sh one;;
esac
