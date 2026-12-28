"""Figures for the entry, final set (2026-12-27). Usage: entry_figs5.py OUTDIR. Curve from solver 2 waveforms and drain_split.py; jolt from every final run of both solvers; field map code from entry_figs3.py."""
import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import sys, numpy as np; import collect_jolt as cj
src=open('entry_figs3.py').read(); exec(src[:src.index('def trace(sp)')]); fsrc=src[src.index('def field(gap'):src.rindex('curve(); jolt(); field()')]; exec(fsrc)
S2=ROOT_+'/analysis/out/run3B/'; T0=2.   # wand and post columns
def trace(tag,sp,key):   # 1 ns average, envelope over 1 ns
    z=np.load(f'{S2}{tag}_{sp}.npz'); t=z['t']; dt=t[1]-t[0]; n=int(round(1e-9/dt)); c=np.concatenate([[0],np.cumsum(z[key])*dt]); i=np.abs(c[n:]-c[:-n])/(n*dt)*1e3; g=np.abs(z['gap']); t0=t[np.argmax(g>.02*g.max())]
    tt=t[n-1:][:len(i)]; st=max(1,int(4e-11/dt)); env=np.array([i[max(0,j-n//2):j+n//2+1].max() for j in range(0,len(i),st)]); return (tt[::st]-t0)*1e9,env
def curve():
    from drain_split import sim
    f,(p,q)=plt.subplots(1,2,figsize=(6.9,2.35),gridspec_kw=dict(wspace=.32))
    for sp,c,l in (('.06',ORANGE,'0.17 ns spark'),('.1',BLUE,'0.3 ns spark')):
        for key,ls in (('out','-'),('lead',(0,(1.2,1.2)))):
            x,y=trace('er20',sp,key); m=(x>-1)&(x<45); p.plot(x[m],y[m],color=c,lw=1.8,ls=ls); print(sp,key,'peak',round(y[m].max(),3),'at',round(x[m][y[m].argmax()],1))
    p.axhline(1,color=RED,lw=1,ls=(0,(4,2))); p.text(.3,1.15,'limit 1.0 mA',va='bottom',fontsize=8); p.axhline(.2,color=SEC,lw=1,ls=(0,(4,2))); p.text(.3,.23,'target 0.2 mA',va='bottom',fontsize=8)
    p.plot([],[],color=ORANGE,lw=1.8,label='0.17 ns spark'); p.plot([],[],color=BLUE,lw=1.8,label='0.3 ns spark'); p.plot([],[],color=INK,lw=1.4,label='over the suit'); p.plot([],[],color=INK,lw=1.4,ls=(0,(1.2,1.2)),label='through the lead')
    p.legend(frameon=False,fontsize=7.5,ncol=2,loc='lower center',bbox_to_anchor=(.5,1.08),columnspacing=1.2,handlelength=1.8); p.set_yscale('log'); p.set(xlim=(0,45),ylim=(1e-3,4),xlabel='Time after the spark starts (ns)',ylabel='Current, 1 ns average (mA)'); p.set_yticks([.001,.01,.1,1],['0.001','0.01','0.1','1']); p.minorticks_off()
    r=sim(keep=True,T=5.); t=np.array([a[0] for a in r['rows']]); v=np.array([a[1] for a in r['rows']]); lb=np.interp(r['last'],t,v)
    q.plot(np.r_[0,t],np.r_[110e3,v],color=BLUE,lw=1.8); q.set_yscale('log'); q.axhline(100,color=SEC,lw=1,ls=(0,(4,2))); q.plot([r['t100']],[100],'o',ms=7,color=BLUE,mec='white',mew=1.5); q.annotate(f"100 V at {r['t100']:.1f} s",(r['t100'],100),xytext=(-36,-13),textcoords='offset points',fontsize=8,ha='center')
    q.plot([r['last']],[lb],'o',ms=7,color=ORANGE,mec='white',mew=1.5); q.annotate(f'last lamp blink,\nabout {round(lb,-1):.0f} V left',(r['last'],lb),xytext=(9,2),textcoords='offset points',fontsize=8); print('last blink',r['last'],lb,'t100',r['t100'])
    q.set(xlim=(0,5),ylim=(20,2e5),xlabel='Time after contact (s)',ylabel='Suit voltage (V)')
    for a in (p,q): a.grid(axis='y',color=GRID,lw=.5); a.set_axisbelow(True)
    save(f,'curve')
R=cj.R; LAB={'.2':'0.6 ns','.1':'0.3 ns','.06':'0.17 ns','.03':'0.085 ns','step':'Instant step'}
def pts(sp,i,foam=True):   # every run with hand and arm, this design (range of spark width, resistor capacitance, grid, both solvers)
    tags=('base','er20','er3','thin','wide','worst','h50','h35','h18','h125','er20h50','er20h35','er20h25','er20h18','er20h125','er20t150','er20h50t150','er20wall','er20wall25') if foam else ('nofoam','nofoam20')
    return [v['w1'][i] for (s,t,q),v in R.items() if q==sp and t in tags]
def jolt():
    f,a=plt.subplots(figsize=(6.9,2.3)); K=['.2','.1','.06','.03','step']; n=len(K)
    for k,sp in enumerate(K):
        y=n-1-k
        for d,o,c in ((pts(sp,1,False),.26,ORANGE),(pts(sp,1),0,BLUE),(pts(sp,0),-.26,AQUA)):
            d=[max(x,3.2e-5) for x in d]
            if not d: continue
            a.plot([min(d),max(d)],[y+o]*2,color=c,lw=2,solid_capstyle='round'); a.plot(d,[y+o]*len(d),'o',ms=5,color=c,mec='white',mew=.8); print(LAB[sp],c,['%.3g'%x for x in (min(d),max(d))],len(d))
    for c,l in ((ORANGE,'over the suit, cup without foam'),(BLUE,'over the suit, this design'),(AQUA,'through the lead, this design')): a.plot([],[],'o-',color=c,ms=5,lw=2,label=l)
    a.set_xscale('log'); a.set(xlim=(3e-5,40),ylim=(-.95,n-.35),yticks=range(n),yticklabels=[LAB[j] for j in K][::-1],xlabel='Peak 1 ns average current (mA)',ylabel='Spark rise time'); a.set_xticks([.0001,.001,.01,.1,1,10],['0.0001','0.001','0.01','0.1','1','10']); a.minorticks_off()
    a.axvline(1,color=RED,lw=1,ls=(0,(4,2))); a.text(1.06,-.88,'limit 1.0',fontsize=8,va='bottom'); a.axvline(.2,color=SEC,lw=1,ls=(0,(4,2))); a.text(.19,-.88,'target 0.2',fontsize=8,va='bottom',ha='right'); a.legend(frameon=False,fontsize=8,ncol=3,loc='upper center',bbox_to_anchor=(.5,1.2),columnspacing=1.2); a.grid(axis='x',color=GRID,lw=.5); a.set_axisbelow(True); save(f,'jolt')
if __name__=='__main__':
    curve(); jolt()
    if 'field' in sys.argv[2:]: field()
