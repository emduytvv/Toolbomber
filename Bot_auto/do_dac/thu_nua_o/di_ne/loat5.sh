P=~/SacNuocAutoClick/.venv/bin/python
while pgrep -f "loat4.sh" >/dev/null; do sleep 2; done
echo "## ca7 lo 24 + 21"; $P khep_kin5.py ca7 152551,152905,153220 --buoc 5 --dai 5; $P khep_kin5.py ca7 085249,085603,085916 --buoc 5 --dai 5
echo "## ca7 DY 11 lo 24 + 21"; DYS=11 $P khep_kin5.py ca7 152551,152905,153220 --buoc 5 --dai 5; DYS=11 $P khep_kin5.py ca7 085249,085603,085916 --buoc 5 --dai 5
for pt in 1 2 3; do echo "## g152 DY11 pt$pt"; DYS=11 $P khep_kin5.py ca7 060749 --gio 152 --dai 5 --pt $pt; done
echo "## 060434 060749 DY11"; DYS=11 $P khep_kin5.py ca7 060434,060749 --buoc 5 --dai 5
echo XONG
