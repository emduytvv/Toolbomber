import sys
exec(open(sys.argv[1]+"/fz5.py").read().split('if __name__==')[0])
R=[]
for s in range(int(sys.argv[2]),int(sys.argv[3])):
    if chay2(s,bd=.056,kt=.03)[0]: R.append(s)
print(R)
