import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import json,re,glob,os
A=ROOT_+'/analysis/out/run3A/'; B=ROOT_+'/analysis/out/run3B/'
R={}
for f in glob.glob(A+'*.txt'):
    n=os.path.basename(f)[:-4]; t=open(f).read().strip().split('\n')[-1]
    m=re.search(r'rise (\S+) ns peak (\S+) A \| (.*)',t)
    if not m: continue
    v=[[float(q) for q in p.split('/')] for p in m[3].split('|')]; tag,sp=n.rsplit('_',1); R[('1',tag,sp)]=dict(rise=float(m[1]),w03=v[0],w1=v[1],w3=v[2],w10=v[3],pk=float(m[2]))
for f in glob.glob(B+'*.txt'):
    n=os.path.basename(f)[:-4]; t=open(f).read().strip().split('\n')[-1]
    if not t.startswith('{'): continue
    o=json.loads(t); tag,sp=n.rsplit('_',1); R[('2',tag,sp)]=dict(w03=[o['lead03'],o['out03']],w1=[o['lead1'],o['out1']],pk=o['spark_pk_A'])
if __name__=='__main__':
    for k in sorted(R): print(k,{a:(tuple(float('%.3g'%q) for q in b) if isinstance(b,list) else b) for a,b in R[k].items()})
