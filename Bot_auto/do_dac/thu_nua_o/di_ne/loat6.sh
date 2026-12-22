P=~/SacNuocAutoClick/.venv/bin/python
while pgrep -f "loat5.sh" >/dev/null; do sleep 2; done
for l in 152551,152905,153220 085249,085603,085916 122353,125542,125856; do DYS=11 $P khep_kin6.py ca7 $l --buoc 5 --dai 5; done
for pt in 1 2 3; do echo "## g152 pt$pt"; DYS=11 $P khep_kin6.py ca7 060749 --gio 152 --dai 5 --pt $pt; done
DYS=11 $P khep_kin6.py ca7 060434,060749 --buoc 5 --dai 5
echo XONG
