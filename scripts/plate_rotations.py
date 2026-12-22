[Reading 98 lines from start (total: 98 lines, 0 remaining)]

import gzip,re,json,numpy as np,shapely
from shapely.geometry import Polygon
from collections import defaultdict,deque
land=np.fromfile('land720.bin',dtype=np.uint8).reshape(360,720)
J,I=np.nonzero(land); lon=I*0.5-179.75; lat=89.75-J*0.5
# --- static polygons
x=gzip.open('Muller_etal_AREPS_2016_StaticPolygons.gpmlz','rt',errors='ignore').read()
feats=re.split(r'<gpml:reconstructionPlateId>',x)[1:]
polys=[]
for k,f in enumerate(feats):
    pid=int(re.search(r'<gpml:value>(\d+)</gpml:value>',f).group(1))
    m=re.search(r'<gml:posList[^>]*>([^<]+)</gml:posList>',x.split('<gpml:reconstructionPlateId>')[k+1] if False else f)
    # the geometry for this feature follows the id; if absent look in next chunk
    if not m and k+1<len(feats): m=re.search(r'<gml:posList[^>]*>([^<]+)</gml:posList>',feats[k+1][:0]) 
    if not m: continue
    v=list(map(float,m.group(1).split()));pts=[(v[i+1],v[i]) for i in range(0,len(v),2)]
    # unwrap lon
    o=[pts[0]];off=0
    for a,b in zip(pts,pts[1:]):
        dx=b[0]-a[0]
        if dx>180: off-=360
        elif dx<-180: off+=360
        o.append((b[0]+off,b[1]))
    net=o[-1][0]-o[0][0]
    if abs(net)>180:
        pole=90 if sum(p[1] for p in o)>0 else -90
        o+= [(o[-1][0],pole),(o[0][0],pole)]
    P=Polygon(o)
    if not P.is_valid: P=P.buffer(0)
    polys.append((pid,P))
print('polys',len(polys),'plates',len(set(p for p,_ in polys)))
plate=np.full(len(lon),-1,int)
for pid,P in polys:
    if P.is_empty: continue
    minx,miny,maxx,maxy=P.bounds
    for sh in (0,-360,360):
        sel=np.nonzero((plate<0)&(lon+sh>=minx)&(lon+sh<=maxx)&(lat>=miny)&(lat<=maxy))[0]
        if len(sel):
            ok=shapely.contains_xy(P,lon[sel]+sh,lat[sel]);plate[sel[ok]]=pid
print('unassigned',(plate<0).sum(),'of',len(plate))
# fallback nearest
grid=np.full((360,720),-1,int);grid[J,I]=plate
q=deque(zip(*np.nonzero(grid>=0)))
while q:
    j,i=q.popleft()
    for dj,di in((0,1),(0,-1),(1,0),(-1,0)):
        nj,ni=j+dj,(i+di)%720
        if 0<=nj<360 and land[nj,ni] and grid[nj,ni]<0: grid[nj,ni]=grid[j,i];q.append((nj,ni))
plate=grid[J,I]
print('still unassigned',(plate<0).sum())
# --- rotations
seqs=defaultdict(list);prev=None
for ln in open('Matthews_etal_GPC_2016_410-0Ma_GK07.rot',errors='ignore'):
    t=ln.split('!')[0].split()
    if len(t)<6: continue
    m,tm,la,lo,an,fx=int(t[0]),float(t[1]),float(t[2]),float(t[3]),float(t[4]),int(t[5])
    a=np.radians(an)/2;L=np.radians(la);O=np.radians(lo)
    q=np.array([np.cos(a),*(np.sin(a)*np.array([np.cos(L)*np.cos(O),np.cos(L)*np.sin(O),np.sin(L)]))])
    key=(m,fx)
    if prev!=key or (seqs[m] and seqs[m][-1][-1][0]>tm): seqs[m].append([])
    seqs[m][-1].append((tm,q,fx));prev=key
def qm(a,b):
    return np.array([a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]])
def slerp(a,b,u):
    d=np.dot(a,b)
    if d<0:b=-b;d=-d
    if d>.9995:r=a+(b-a)*u;return r/np.linalg.norm(r)
    th=np.arccos(d);return (np.sin((1-u)*th)*a+np.sin(u*th)*b)/np.sin(th)
def rel(m,t):
    ss=seqs.get(m)
    if not ss:return None
    best=None
    for s in ss:
        if s[0][0]<=t<=s[-1][0]:best=s;break
    if best is None:
        best=max(ss,key=lambda s:s[-1][0]);t=min(t,best[-1][0]) if t>best[-1][0] else max(t,best[0][0])
    for (t0,q0,f),(t1,q1,_) in zip(best,best[1:]):
        if t0<=t<=t1:
            u=0 if t1==t0 else (t-t0)/(t1-t0);return slerp(q0,q1,u),best[0][2]
    return best[-1][1],best[0][2]
def absr(m,t,d=0):
    if m==0 or d>12:return np.array([1.,0,0,0])
    r=rel(m,t)
    if r is None:return np.array([1.,0,0,0])
    q,f=r
    return qm(absr(f,t,d+1),q) if f!=0 else q
ids=sorted(set(plate.tolist()));idx={p:i for i,p in enumerate(ids)}
print('land plates',len(ids))
TS=list(range(0,251,5));Q=[[np.round(absr(p,t),4).tolist() for t in TS] for p in ids]
ant=idx.get(802,-1)
src=np.full((360,720),9999,int);src[J,I]=[idx[p] for p in plate]
rle=[];flat=src.ravel().tolist();k=0
while k<len(flat):
    n=1
    while k+n<len(flat) and flat[k+n]==flat[k]:n+=1
    rle+=[flat[k],n];k+=n
json.dump({'Q':Q,'rle':rle,'ids':ids,'ant':ant},open('rot.json','w'),separators=(',',':'))
import os;print('rle runs',len(rle)//2,'bytes',os.path.getsize('rot.json'),'ant',ant,[ (p,np.round(Q[idx[p]][50],3).tolist()) for p in (101,701,201,801,501)  if p in idx][:5])

[executed on device: omarchy (255a3a0a-5785-427e-b753-ee9d0d669d0e)]