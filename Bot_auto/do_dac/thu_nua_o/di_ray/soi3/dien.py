import re
F="/Users/duy/Toolbomber/Bot_auto/tai_lieu/phan_tich/20261223_ray_code_soi3.md"; O="/private/tmp/claude-501/-Users-duy-Toolbomber/fb58f122-2aca-4efe-a358-63f1b25d7f92/tasks/bv721fbyt.output"
L=[l for l in open(O) if l.startswith("va ")][-2:]; a,b=(int(re.search(r"canh dinh (\d+)",l).group(1)) for l in L); s=open(F).read()
s=s.replace("@@VA@@","Thêm 300 cảnh 3000–3300: số cảnh dính %d → %d; 12 / 26 nhịp bậc 2 bị thước bác."%(a,b)); open(F,"w").write(s); print(L,"@@" in s)
