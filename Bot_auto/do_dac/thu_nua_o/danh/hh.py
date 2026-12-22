import sys
R='/Users/duy/Toolbomber/Bot_auto'
sys.path[:0]=[R+'/nao_pro',R+'/nao',R+'/mon',R+'/do_dac',R+'/cham']
import nua_o, duong
from duong import phu_nho
VT={6:200.,7:230.,8:262.,9:288.,10:334.}
def toc(t): return VT.get(int(t or 9),288.)
