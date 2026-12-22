P=~/SacNuocAutoClick/.venv/bin/python
echo "## ca6 khong uu tien lan (HEP 0) lo 24"; HEP=0.0000001 $P khep_kin4.py ca6 152551,152905,153220 --buoc 5 --dai 5
echo "## ca6 060434,060749"; $P khep_kin4.py ca6 060434,060749 --buoc 5 --dai 5
echo "## lo 22 23"; $P khep_kin4.py goc,ca6 122353,125542,125856 --buoc 5 --dai 5
echo XONG
