import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
import numpy as np
S=ROOT_+'/analysis/spark_law/runs/'; dt=.01e-9; N=2**14
def L(n): z=np.load(S+n); return z['t'],z['isp'],z['out'],z['lead']
def pk(x,w=1e-9): n=int(round(w/dt)); c=np.cumsum(np.r_[np.zeros(n),x]); return 1e3*abs((c[n:]-c[:-n])/n).max()
f=np.fft.rfftfreq(N,dt)
def mk(name,a,thr):
    t,i,o,l=L(name); e=np.exp(-a*np.arange(len(i))*dt); I=np.fft.rfft(i*e,N); O=np.fft.rfft(o*e,N)
    return np.where(abs(I)>thr*abs(I).max(),O/np.where(I==0,1,I),0)
def app(h,i,a,M=7000):
    i=np.r_[i,np.zeros(max(0,M-len(i)))][:N]; k=np.arange(len(i)); p=np.fft.irfft(np.fft.rfft(i*np.exp(-a*k*dt),N)*h,N)[:M]
    return p*np.exp(a*np.arange(M)*dt)
for src in('i50_.03.npz','i50_.06.npz'):
  for tc in(3e-9,6e-9,10e-9):
    h=mk(src,1/tc,1e-4); r=[]
    for n in('.03','.06','.1','.2','.33'):
        t,i,o,l=L(f'i50_{n}.npz'); p=app(h,i,1/tc,min(len(i),7000)); r.append('%s: %.3f/%.3f'%(n,pk(p),pk(o[:len(p)])))
    print(src,'tc',tc*1e9,'pred/direct ',' '.join(r))
h=mk('i50_.03.npz',1/6e-9,1e-4)
for g in(.1,.3,.6,1,1.5,1.8,2,2.5,3,4,6): print('GHz',g,'|H| %.2e'%abs(h[np.argmin(abs(f-g*1e9))]),end='; ')
print()
for n in('.03','.06','.1','.2','.33'):
    t,i,o,l=L(f'i50_{n}.npz'); print(n,len(i),'channel charge nC',i.sum()*dt*1e9,'start',i[:3],'out end mA',1e3*abs(o[-300:]).max())
