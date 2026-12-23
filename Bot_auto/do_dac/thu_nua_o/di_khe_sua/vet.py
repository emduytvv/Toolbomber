import sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
sys.path.insert(0,"/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe")
import luoi2 as L
def main():
    ms,h1,h2,l=map(float,sys.argv[1:5]);h1=int(h1);h2=int(h2); n=L.tao(69)
    for b in (False,True): print(L.chay(n,ms,b,h1,h2,l,vet=True))
if __name__=="__main__":
    sys.path.insert(0,'/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe'); main()
