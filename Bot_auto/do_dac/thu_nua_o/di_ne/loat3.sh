P=~/SacNuocAutoClick/.venv/bin/python
echo "## lo 21"; $P khep_kin3.py goc,ca5 085249,085603,085916 --buoc 5 --dai 5
for e in 0.13 0.26; do echo "## HEP $e lo 24"; HEP=$e $P khep_kin3.py ca5 152551,152905,153220 --buoc 5 --dai 5; done
echo "## HEP 0 lo 24"; HEP=0.0000001 $P khep_kin3.py ca5 152551,152905,153220 --buoc 5 --dai 5
echo "## 060434+060749 toan tran"; $P khep_kin3.py goc,ca5 060434,060749 --buoc 5 --dai 5
echo XONG
