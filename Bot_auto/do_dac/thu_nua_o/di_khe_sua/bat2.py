import sys, runpy, pathlib
sys.path.insert(0,'/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe')
def main():
    root = pathlib.Path.cwd()
    sys.path[:0] = [str(root/'nao_pro'), str(root/'nao')]
    import nap;nap.nap()
    import vong_pro
    doc = vong_pro.doc_tsp
    def bat(*a, **kw):
        r = doc(*a, **kw)
        r['nua_o']['di_khe'] = True
        return r
    vong_pro.doc_tsp = bat
    sys.argv = sys.argv[1:]
    runpy.run_path(sys.argv[0],run_name='__main__')
if __name__ == "__main__":
    main()
