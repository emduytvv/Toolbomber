#!/bin/bash
# n.sh CAY SCRIPT ... : 1 tien trinh qua nang.sh
cd "$(dirname "$0")"; export PYTHONHASHSEED=0 GOC_BA=$PWD/$1; shift
exec bash /Users/duy/Toolbomber/.claude/worktrees/agent-adcf345296014518c/Bot_auto/do_dac/nang.sh $HOME/SacNuocAutoClick/.venv/bin/python -B "$@"
