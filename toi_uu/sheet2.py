"""sheet2.py OUT T_F5 A B [STEP] -> ghép khung cột giữa (toàn chiều cao bàn), mốc tính từ T_F5"""
import os, sys, cv2, numpy as np
fs = sorted(os.listdir("rec")); out, T, a0, a1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
step = int(sys.argv[5]) if len(sys.argv) > 5 else 2
sel = [f for f in fs if a0 < float(f[:-4]) - T < a1][::step]; ims = []
for f in sel[:30]:
    a = cv2.imread("rec/" + f)[60:590, 240:400].copy(); cv2.putText(a, f"{float(f[:-4]) - T:.2f}", (3, 18), 0, 0.55, (0, 0, 255), 2); ims.append(a)
while len(ims) % 10: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 10]) for i in range(0, len(ims), 10)])); print(len(sel), "khung")
