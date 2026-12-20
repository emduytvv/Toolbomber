import re,glob,json,os
d=json.load(open("root/project/deck.json")); css=open("root/project/deck.css").read(); out='<html><head><meta charset=utf8><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap"><style>@page{size:1920px 1080px;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}section{break-after:page}section:last-child{break-after:auto}body{margin:0}section{width:1920px;height:1080px;overflow:hidden;position:relative}'+css+'</style></head><body>'
import importlib.util
src=open("dung.py").read(); B=eval(re.search(r'^B=(dict\(.*\))$',src,re.M).group(1)); inv={v:k for k,v in B.items()}
for i in d["order"]: out+=re.sub(r'/_blob/(\w+)',lambda m:os.path.abspath(f"strip/{inv[m.group(1)]}.jpg"),open(f"root/project/slides/{i}.html").read())
open("xem.html","w").write(out+"</body></html>")
