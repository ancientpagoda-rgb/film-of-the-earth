[Reading 22 lines from start (total: 22 lines, 0 remaining)]

# Builds the compact sea-level table embedded in index.html (SLT).
# Inputs (from EarthByte/pyBacktrack, pybacktrack/bundle_data/sea_level/):
#   Miller2024_SealevelCurve.dat, Haq2024_Hybrid_SealevelCurve.dat
import numpy as np, json
def load(f):
    r=[]
    for l in open(f):
        t=l.replace('\t',' ').split()
        if len(t)>=2 and not l.startswith('>'):
            try: r.append((float(t[0]),float(t[1])))
            except ValueError: pass
    return np.array(sorted(r))
M=load('Miller2024_SealevelCurve.dat'); H=load('Haq2024_Hybrid_SealevelCurve.dat')
pts=[]
for a in np.arange(0,0.13,0.001):            # 0-130 ka: 1 kyr bins (Miller 2024)
    m=(M[:,0]>=a)&(M[:,0]<a+.001); pts.append((a+.0005, M[m,1].mean() if m.any() else np.interp(a+.0005,M[:,0],M[:,1])))
for a in np.arange(.13,66,.5):               # 0.13-66 Ma: 0.5 Myr bins (Miller 2024)
    m=(M[:,0]>=a)&(M[:,0]<a+.5); pts.append((a+.25, M[m,1].mean() if m.any() else np.interp(a+.25,M[:,0],M[:,1])))
for a in np.arange(66,206,1.0):              # 66-205 Ma (Haq 2014/2017, Haq & Ogg 2024)
    pts.append((a,np.interp(a,H[:,0],H[:,1])))
pts.append((300,pts[-1][1]))                 # older than 205 Ma: held constant
json.dump([[round(a,4),round(float(v),1)] for a,v in pts],open('sl.json','w'),separators=(',',':'))

[executed on device: omarchy (255a3a0a-5785-427e-b753-ee9d0d669d0e)]