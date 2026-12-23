#!/bin/bash
# viet -> HTML -> PDF -> PNG tung trang de soi.  bash in.sh DU_LIEU.pkl THU_MUC_TAM
set -e
D="$(cd "$(dirname "$0")" && pwd)"; G="$(cd "$D/../../.." && pwd)"; K="$1"; W="$2"; mkdir -p "$W"
~/SacNuocAutoClick/.venv/bin/python -B "$D/viet.py" "$K" "$D/lo28.html"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --user-data-dir="$W/chrome" --no-pdf-header-footer --virtual-time-budget=6000 --print-to-pdf="$G/tai_lieu/lo28_ket_qua.pdf" "file://$D/lo28.html" 2>/dev/null
~/SacNuocAutoClick/.venv/bin/python -B - "$G/tai_lieu/lo28_ket_qua.pdf" "$W" <<'P'
import sys, Quartz as Q
from Foundation import NSURL
d = Q.CGPDFDocumentCreateWithURL(NSURL.fileURLWithPath_(sys.argv[1])); n = Q.CGPDFDocumentGetNumberOfPages(d); print("PDF", n, "trang")
for i in range(1, n + 1):
    p = Q.CGPDFDocumentGetPage(d, i); b = Q.CGPDFPageGetBoxRect(p, Q.kCGPDFMediaBox); W, H = 1600, 900; k = W / b.size.width
    c = Q.CGBitmapContextCreate(None, W, H, 8, W * 4, Q.CGColorSpaceCreateDeviceRGB(), Q.kCGImageAlphaPremultipliedLast); Q.CGContextScaleCTM(c, k, k); Q.CGContextDrawPDFPage(c, p)
    t = Q.CGImageDestinationCreateWithURL(NSURL.fileURLWithPath_("%s/t%d.png" % (sys.argv[2], i)), "public.png", 1, None); Q.CGImageDestinationAddImage(t, Q.CGBitmapContextCreateImage(c), None); Q.CGImageDestinationFinalize(t)
P
