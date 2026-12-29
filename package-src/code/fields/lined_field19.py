"""DC field with the lining in place (lining is a conductor at DC): cup bore steps from 60.3 to 45.3 mm radius, 80 mm behind the mouth."""
import field_map as fm, inspect
src=inspect.getsource(fm); a="lab[cup|wallz]=2"; assert src.count(a)==1
src=src.replace(a,a+"\n    rl=p['cr']-.0191; zl=L-.09; lab[(R>=rl-t)&(R<=p['cr'])&(Z<=zl-.0075+t)&(Z>=zb)]=2; lab[((R-rl-.0075)**2+(Z-zl+.0075)**2<=(.0075+t)**2)&(R<=p['cr'])]=2")
src=src.replace("r=axis([(0,.018,h),(p['cr']-.004","r=axis([(0,.018,h),(p['cr']-.022").replace("reg=dict(","reg=dict(lining_edge=vac&(RC>p['cr']-.024)&(RC<p['cr'])&(abs(ZC-(L-.09))<.012),lining=vac&(RC<p['cr']-.0191)&(RC>p['cr']-.022)&(ZC<L-.1)&(ZC>.05),")
ns={'__name__':'x'}; exec(src,ns)
for g in (.35,.28,.25,.1,.02):
    o,s=ns['solve'](g,5e-4,wand=.65,grip=.2,tipl=.2,dep=.37,post=.21); print(f"LS-18 tip {1e3*g:.0f} mm from pad | "+' '.join(f"{k} {v:.2g}" for k,v in o.items()))
