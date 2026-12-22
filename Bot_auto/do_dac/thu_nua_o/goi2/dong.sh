#!/bin/bash
# dong.sh TEN: dong bang cay worktree hien tai thanh ./TEN (nao_pro, nao, mon chep; con lai lien ket)
cd "$(dirname "$0")"; W=/Users/duy/Toolbomber/.claude/worktrees/agent-adcf345296014518c/Bot_auto; mkdir $1 || exit 1
for d in nao_pro nao mon; do cp -R $W/$d $1/$d; done; for d in bo_nho cham do_dac nao_boss nao_boss_moi san_boss tai_lieu; do ln -s $W/$d $1/$d; done
