import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
import runpy,io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(ROOT_+'/analysis/spark_law/shortcut_check.py')
mk,app,pk=g['mk'],g['app'],g['pk']; a=1/8e-9; hs=[mk('i50_.03.npz',a,1e-4),mk('i50_.06.npz',a,1e-4)]
def law(d,v,flat,C,V0=110e3):
    s=2e-14; I=[];V=V0;k=0
    while V>30 and k*s<60e-9:
        x=min(v*k*s/(d*.1),.99); i=44e-6*V**1.5*x*x if flat else 37e-6*V**1.5*x/(1-x); V=max(V-i*s/C,0); I.append(i); k+=1
    m=len(I)//500*500; return np.array(I[:m]).reshape(-1,500).mean(1)
for C in(.04e-12,.055e-12):
  for flat in(0,1):
    for d in(1,2,3,5,10):
      r=[]
      for v in(1e6,2e6,3e6):
        q=law(d,v,flat,C); b=q.argmax(); ri=(np.argmax(q>.9*q[b])-np.argmax(q>.1*q[b]))*.01
        r.append('%.2f ns %.1f A: %s /0.3ns %.2f'%(ri,q[b],' '.join('%.3f'%pk(app(h,q,a)) for h in hs),pk(app(hs[0],q,a),.3e-9)))
      print('flat' if flat else 'point',d,'mm |',' | '.join(r))
