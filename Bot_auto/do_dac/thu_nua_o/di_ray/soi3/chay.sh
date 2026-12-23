#!/bin/bash
P=~/SacNuocAutoClick/.venv/bin/python; N=/Users/duy/Toolbomber/Bot_auto/do_dac/nang.sh; cd /private/tmp/claude-501/s/072625228524/scratchpad/soi3/s; export NANG_SO=4
r() { bash $N $P -I "$2" "$3" "$4" "$5" > $1.txt 2>&1; }
( r a56 fz2.py 0 700 "bd=.056,kt=.03"; r a0 fz2.py 0 700 "bd=.0,kt=.0"; r n56 fz6.py 3000 4400 "bd=.056,kt=.03"; r u2 u2.py ) &
( r a116 fz2.py 0 700 "bd=.116,kt=.03"; r ak4 fz2.py 700 1400 "bd=.116,kt=.03,kmax=4"; r a96 fz2.py 1400 2000 "bd=.116,kt=.03,toc=.96"; r dat56 fz6.py 3000 4000 "bd=.056,kt=.03,dat=True"; r u5 u5.py ) &
( r v56 fz4.py 0 1000 "bd=.056,kt=.03"; r v116 fz4.py 0 1000 "bd=.116,kt=.03"; r t56 fz6t.py 3000 4400 "bd=.056,kt=.03" ) & wait
