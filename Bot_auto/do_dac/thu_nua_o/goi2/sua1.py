# liet ke cho sua (chi in), de Edit chinh xac
import re
s=open('/Users/duy/Toolbomber/.claude/worktrees/agent-adcf345296014518c/Bot_auto/nao_pro/vong_noi.py').read()
for k in ('duyet_tai','duyet_don','_duyet_sau','du_sat','du_rut','tre_cuoi','tre_nhat','w_min'):
    print(k,[s[:m.start()].count('\n')+1 for m in re.finditer(k,s)])
