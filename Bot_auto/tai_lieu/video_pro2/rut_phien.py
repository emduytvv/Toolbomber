"""Rut phan CHU cua 1 hay nhieu phien Codex bi dut (loi no noi + lenh da chay), bo anh, de phien moi lam tiep ma khong phai xem lai tu dau.
   python3 rut_phien.py ID [ID...] > ghi_chu.md"""
import glob, json, os, sys
for i in sys.argv[1:]:
    f = sorted(glob.glob(os.path.expanduser("~/.codex/sessions/*/*/*/*%s.jsonl" % i)))[-1]; print("## Phien", i, "\n"); anh = 0
    for l in open(f, errors="ignore"):
        if '"input_image"' in l: anh += l.count('"input_image"')
        if '"response_item"' not in l: continue
        p = json.loads(l).get("payload", {}); k = p.get("type")
        if k == "message" and p.get("role") == "assistant": print("- NHAN XET:", " ".join(c.get("text", "") for c in p.get("content", [])).strip(), "\n")
        elif k in ("function_call", "custom_tool_call", "local_shell_call"):
            a = str(p.get("arguments") or p.get("input") or p.get("action") or ""); 
            if "view_image" in (p.get("name") or "") or ".jpg" in a or ".png" in a: print("- da xem / cat:", " ".join(a.split())[:300])
    print("\n(so anh da xem: %d)\n" % anh)
