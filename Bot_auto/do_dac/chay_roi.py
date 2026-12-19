"""Chay lenh tach han khoi phien Claude (phien tat khong keo chet theo).   python3 do_dac/chay_roi.py LOG lenh tham_so...   In PID."""
import os, subprocess, sys
p = subprocess.Popen(sys.argv[2:], stdin=subprocess.DEVNULL, stdout=open(sys.argv[1], "ab"), stderr=subprocess.STDOUT, start_new_session=True); print(p.pid)
