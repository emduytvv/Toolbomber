#!/bin/bash
# c.sh CAY DOI CANH... : vai canh, 1 tien trinh, LUON qua nang.sh (tu doi khi co tran that)
cd "$(dirname "$0")"; W=/Users/duy/Toolbomber/.claude/worktrees/agent-adcf345296014518c/Bot_auto
case $1 in w) export GOC_BA=$W;; g) export GOC_BA=$PWD/goc/Bot_auto;; *) export GOC_BA=$1;; esac; shift
bash $W/do_dac/nang.sh $HOME/SacNuocAutoClick/.venv/bin/python -B ${S:-ca1.py} "$@" 2>&1
