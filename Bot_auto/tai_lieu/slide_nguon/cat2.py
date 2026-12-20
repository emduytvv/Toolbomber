import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
V=sys.argv[1]; os.makedirs("g",exist_ok=True)
D={"03":3.82,"22":4.08,"18":3.83,"33":4.05,"39":3.95,"15":3.68,"28":3.84,"13":3.94,"26":3.95,"06":3.74,"01":-53.14,"40":4.05,"12":3.91,"09":None,"21":3.78,"23":3.81,"34":4.0}
J={"thu":("39",[22.5,22.8,23.0,23.2,23.35,23.5,23.65,23.9]),
"nhaybong":("15",[148.5,148.9,149.1,149.2,149.3,149.4,149.55,149.75]),
"phan":("28",[29.3,29.6,29.75,29.9,30.0,30.15,30.35,30.6]),
"hangke":("18",[63.9,64.15,64.35,64.5,64.7,64.85,65.0,65.2]),
"xuyen":("15",[139.4,140.0,140.4,140.6,140.85,141.0,141.15,141.4]),
"day":("13",[33.6,34.4,34.9,35.3,35.6,35.85,36.0,36.3]),
"trong":("26",[36.5,36.8,36.95,37.1,37.3,37.5,37.75,38.0]),
"bay":("12",[39.6,40.0,40.3,40.5,40.7,41.0]),
"cho":("06",[38.9,39.9,41.5,42.6,42.95,43.2,43.35,43.6]),
"quaytia":("32",[79.2,79.5,79.7,79.85,80.0,80.2,80.6,81.1]),
"dinh2":("33",[57.3,57.6,57.8,57.9,58.0,58.1,58.2,58.5])}
D["32"]=None
import json
def off(t):
    d=json.load(open(f"{V}/tran_{t}/thoi_gian.json")); return D.get(t) or d["t0"]-d["clip0"]
def mot(a):
    n,t,i,s=a; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s+off(t)),"-i",f"{V}/tran_{t}/tran.mp4","-frames:v","1","-vf","crop=728:632:20:45","-q:v","2",f"g/{n}_{i:02d}.jpg"],check=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(mot,[(n,t,i,s) for n,(t,L) in J.items() for i,s in enumerate(L,1)]))
for n in J: subprocess.run(["ffmpeg","-v","error","-y","-i",f"g/{n}_%02d.jpg","-vf","scale=440:-1,tile=4x2:padding=4","-frames:v","1",f"{n}_tam.jpg"])
