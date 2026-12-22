import json
T={'t':'tron_diem','h':'hen_chac','k':'tha_khe','r':'ra_chac','b':'bang_chac'}
def doi(c):
    a,_,b=c.partition('+'); d={'vong.'+T[x]:True for x in a if x in T}; d.update(json.loads(b) if b else {}); return json.dumps(d)
