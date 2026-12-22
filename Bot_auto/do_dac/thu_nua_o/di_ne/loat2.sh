P=~/SacNuocAutoClick/.venv/bin/python
while pgrep -f "khep_kin.py gio" >/dev/null; do sleep 2; done
for pt in 1 2 3; do echo "## g152 pt$pt"; $P khep_kin2.py goc,ca2,ca4 060749 --gio 152 --dai 5 --pt $pt; done
echo "## 060434"; $P khep_kin2.py ca2,ca4 060434 --buoc 6 --dai 5
echo "## ca4 lo 24"; $P khep_kin2.py ca4 152551,152905,153220 --buoc 5 --dai 5
echo XONG
