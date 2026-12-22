#!/bin/bash
# l.sh CAY CO RA.jsonl : 187 canh cua kiem_nhanh, tung tran mot lenh ngan
cd "$(dirname "$0")"; for t in 232748 232433 060749 060434; do bash n.sh $1 to.py $3 $2 ${t}:luoi 2>&1 | cut -c1-300; done
