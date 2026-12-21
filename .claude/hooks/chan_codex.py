"""Chot: chua goi skill codex-soi thi khong duoc chay `codex exec` (nguoi dung duyet 21/12/2026).

    chan_codex.py ghi     PostToolUse(Skill): ghi dau phien nay vua goi codex-soi
    chan_codex.py chan    PreToolUse(Bash): lenh (hoac file .sh trong lenh) chay `codex exec` ma chua co dau trong HAN giay -> chan
"""
import json, os, re, sys, time

HAN = 2 * 3600
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHAY = re.compile(r"\bcodex\s+exec\s+(resume\b|-)")      # chi bat lenh chay that; `pgrep "codex exec"` khong dinh


def doc(f):
    try:
        with open(f, encoding="utf-8", errors="replace") as d: return d.read(200000)
    except OSError: return ""


def main():
    x = json.load(sys.stdin); v = x.get("tool_input") or {}
    dau = "/private/tmp/claude_codex_soi_" + re.sub(r"[^A-Za-z0-9-]", "", x.get("session_id") or "khong-ro")
    if sys.argv[1] == "ghi":
        if (v.get("skill") or "").split(":")[-1] == "codex-soi": open(dau, "w").close()
        return
    lenh = v.get("command") or ""; cwd = x.get("cwd") or GOC
    sh = {os.path.join(cwd, os.path.expanduser(f)) for f in re.findall(r"[^\s'\";|&()<>]+\.sh\b", lenh)}
    if not (CHAY.search(lenh) or any(CHAY.search(doc(f)) for f in sh)): return
    if os.path.exists(dau) and time.time() - os.path.getmtime(dau) < HAN: return
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
          "permissionDecisionReason": "CHAN: phien nay chua goi skill codex-soi (hoac da qua 2 gio). Goi cong cu Skill voi skill = codex-soi, "
                                      "viet de bai chep NGUYEN khung, roi chay lai lenh nay. Dung tim duong vong."}}))


if __name__ == "__main__":
    main()
