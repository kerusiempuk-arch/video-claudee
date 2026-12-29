import json,numpy as np
R=json.load(open('trk.json'))
ts=np.array([r['t'] for r in R])
def off(t): return (224,-22) if 17.75<t<18.75 else (228,-50)
B,S=[],[]
for r in R:
  t=r['t'];b,s=r['b'],r['s'];ox,oy=off(t)
  bo=b[0]>=.5 or (b[0]>.4 and abs(b[1]-s[1]-ox)<16)
  so=s[0]>=.5 or (s[0]>.4 and bo and abs(b[1]-s[1]-ox)<16)
  if bo:B.append((t,b[1],b[2]))
  elif so:B.append((t,s[1]+ox,s[2]+oy))
  if so:S.append((t,s[1],s[2]))
  elif bo:S.append((t,b[1]-ox,b[2]-oy))
def at(L,t):
  L=np.array(L);return float(np.interp(t,L[:,0],L[:,1])),float(np.interp(t,L[:,0],L[:,2]))
seen={r['t']:(r['b'][0],r['s'][0]) for r in R}
