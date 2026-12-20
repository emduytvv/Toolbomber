import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
V=sys.argv[1]; os.makedirs("g",exist_ok=True)
D={"03":3.82,"22":4.08,"18":3.83,"33":4.05,"39":3.95,"15":3.68,"28":3.84,"13":3.94,"26":3.95,"06":3.74,"01":-53.14,"40":4.05,"12":3.91,"09":None,"21":3.78,"23":3.81,"34":4.0}
J={"mat":("09",[170.6,171.2,171.6,171.8,172.0,172.3,172.8,173.6]),
"khien":("12",[65.8,66.4,66.8,67.0,67.2,67.4,67.7,68.2]),
"chan":("40",[24.2,24.5,24.7,25.0,25.3,25.6,25.9,26.2]),
"re":("15",[112.4,112.8,113.0,113.2,113.4,113.6,113.9,114.2]),
"bang":("29",[14.4,14.7,14.9,15.1,15.3,15.6]),
"soi":("30",[0.3,0.8,1.4,2.2,2.9,3.3]),
"tieu":("40",[22.75,22.95,23.07,23.2,23.42,23.6]),
"tru":("03",[78.2,78.6,78.8,79.1,79.25,79.4]),
"dinh":("22",[55.6,55.9,56.2,56.3,56.4,56.55]),
"truc":("18",[33.4,33.7,33.9,34.1,34.6,34.9,35.1,35.3])}
D["32"]=None
import json
def off(t):
    d=json.load(open(f"{V}/tran_{t}/thoi_gian.json")); return D.get(t) or d["t0"]-d["clip0"]
def mot(a):
    n,t,i,s=a; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s+off(t)),"-i",f"{V}/tran_{t}/tran.mp4","-frames:v","1","-vf","crop=728:632:20:45","-q:v","2",f"g/{n}_{i:02d}.jpg"],check=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(mot,[(n,t,i,s) for n,(t,L) in J.items() for i,s in enumerate(L,1)]))
for n in J: subprocess.run(["ffmpeg","-v","error","-y","-i",f"g/{n}_%02d.jpg","-vf","scale=440:-1,tile=4x2:padding=4","-frames:v","1",f"{n}_tam.jpg"])
