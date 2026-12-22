#!/bin/bash
# chay.sh CAY CO.json RA.jsonl "TRAN ..." "LECH ..." [--gio ca]    moi lenh ngan, qua nang.sh, 2 tien trinh
cd "$(dirname "$0")"; G2=$PWD; CAY=$1; CO=$2; RA=$3; TR=$4; LE=$5; shift 5
W=/Users/duy/Toolbomber/.claude/worktrees/agent-adcf345296014518c/Bot_auto
for t in $TR; do GOC_BA=$CAY bash $W/do_dac/nang.sh $HOME/SacNuocAutoClick/.venv/bin/python -B ks3.py $CO $t --lech=${LE// /,} --luong 2 --ra $RA "$@"; done
echo XONG
