"""VER=<commit> | thu muc: nap 4 mo dun loi tu do"""
import os,sys,types,subprocess
def nap():
    V=os.environ.get('VER')
    if not V: return
    for ten in ('duong_nc','vong_noi','di_khe','nao_pro'):
        t=open(V+'/'+ten+'.py').read() if V[0]=='/' else subprocess.check_output(['git','show',V+':Bot_auto/nao_pro/'+ten+'.py'])
        obj=types.ModuleType(ten);obj.__file__=os.getcwd()+'/nao_pro/'+ten+'.py';sys.modules[ten]=obj
        exec(compile(t,obj.__file__,'exec'),obj.__dict__)
