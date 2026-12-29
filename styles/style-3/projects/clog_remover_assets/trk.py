import cv2,numpy as np,subprocess,json
from multiprocessing import Pool
cv2.setNumThreads(1)
T0,T1=8.0,27.1
ref=cv2.imread('f_14.png')
S=.5
# templat: (nama, kotak dlm f_14, pusat plat)
TP={'b':((270,605,175,150),(343,676)),'s':((112,625,62,125),(116,725))}
TP['s']=((112,622,64,130),(116,725))
V=[]
for n,((x,y,w,h),(px,py)) in TP.items():
  for sc in (.7,.76,.82,.88,.94,1,1.06,1.12):
    for an in (-6,-3,0,3,6):
      cx,cy=x+w/2,y+h/2
      M=cv2.getRotationMatrix2D((cx,cy),an,sc*S); tw,th=int(w*sc*S),int(h*sc*S)
      M[0,2]+=tw/2-cx; M[1,2]+=th/2-cy
      V.append((n,sc,an,cv2.warpAffine(ref,M,(tw,th),flags=cv2.INTER_AREA),M@np.array([px,py,1])))
def job(k):
  t=T0+k*.1
  b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i','raw.mp4','-frames:v','1','-vf','scale=540:960','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
  if len(b)<540*960*3:return None
  f=np.frombuffer(b,np.uint8).reshape(960,540,3); f=f[200:680]
  o={'t':round(t,2)}
  for n,sc,an,tp,pp in V:
    if an and abs(an)>3 and not 17<t<19: continue
    r=cv2.matchTemplate(f,tp,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r)
    if v>o.get(n,(0,))[0]: o[n]=(round(float(v),2),round((l[0]+pp[0])*2),round((l[1]+pp[1]+200)*2),sc,an)
  return o
if __name__=='__main__':
  with Pool(4) as p: R=[r for r in p.map(job,range(int((T1-T0)*10))) if r]
  json.dump(R,open('trk.json','w'))
  for r in R: print(r['t'],r.get('b'),r.get('s'))
