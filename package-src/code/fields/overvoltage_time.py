"""How long a resistor sees more than its rating after contact. A ladder: 6 clip, 10 rod and 3 post resistors, each with its own
capacitance, and stray capacitance from every joint, and from the 160 mm tip, to the cup and lander. Rod parts from the grip: 100, 200, 200, then seven of 100 megohm. At time 0 the tip end of the rod is joined to the pad.
Before that the clip, lead and rod sit at 110 kV and the post at zero. Linear parts, no flashover. Nothing here is measured."""
import numpy as np
from scipy.linalg import expm
def run(cpart,cstray):
    R=[100e6]*7+[200e6]*2+[100e6]*7+[200e6]*3; L=[.058]*16+[.0627]*3; n=len(R)-1   # inner joints; suit held at 110 kV, lander end at 0
    C=np.zeros((n,n)); G=np.zeros((n,n)); cs=np.array([cstray*(L[i]+L[i+1])/2 for i in range(n)])
    cs[5]+=1.1*30e-12+2e-12                                       # lead between clip and rod, about 30 pF per meter to its surroundings
    for i,r in enumerate(R):
        for a,b in ((i-1,i),(i,i-1)):
            if 0<=a<n:
                C[a,a]+=cpart; G[a,a]+=1/r
                if 0<=b<n: C[a,b]-=cpart; G[a,b]-=1/r
    ct=cstray*.16; C+=np.diag(cs); C[15,15]+=ct                    # the tip's own stray capacitance, charged before contact
    V0=110e3; j=15; v=np.array([V0]*(j)+[None]+[0.]*(n-j-1),dtype=object)
    # tip joint: the two halves meet, charge is shared at once
    vb=np.array([V0]*n); vb[j+1:]=0; vb[j]=0; idx=np.arange(n)
    # charge on every joint before contact, rod side at 110 kV with no drop, pad side at zero; joint j takes both halves
    q=np.zeros(n); up=np.array([V0]*n,float)
    for i in range(n): q[i]=cs[i]*(V0 if i<j else 0)
    q[j]=(cs[j]/2+ct)*V0
    b=np.zeros(n); b[0]=1
    v=np.linalg.solve(C,q+b*cpart*V0); vs=np.linalg.solve(G,b*V0/R[0])
    A=-np.linalg.solve(C,G); out=[]
    t=np.concatenate([[0],np.geomspace(1e-7,.1,400)])
    for x in t:
        y=vs+expm(A*x)@(v-vs); d=np.abs(np.diff(np.concatenate([[V0],y,[0]]))); out.append((max(d[6],d[9:16].max()),d[16:].max(),d[:6].max(),d[7:9].max()))
    out=np.array(out); last=lambda k,lim:(t[out[:,k]>lim].max()*1e3 if (out[:,k]>lim).any() else 0)
    return out[0],last(0,15.8e3),last(1,20e3),last(2,15.8e3),last(3,20e3)
for cp in (.3e-12,.6e-12):
    for st in (8e-12,16e-12,25e-12):
        o,a,b,c,e=run(cp,st); print(f'part {cp*1e12:.1f} pF, stray {st*1e12:.0f} pF per meter: first instant rod part {o[0]/1e3:.0f} kV, post part {o[1]/1e3:.0f} kV, clip part {o[2]/1e3:.0f} kV | over rating for: rod {a:.2f} ms, post {b:.2f} ms, clip {c:.2f} ms, 200 megohm rod part {e:.2f} ms')
