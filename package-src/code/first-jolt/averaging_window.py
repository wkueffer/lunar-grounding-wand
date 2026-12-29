"""The declared case read with different averaging windows (program B, catalog capacitance, followed for 70 ns). Usage: python3 averaging_window.py FOLDER, where FOLDER holds the .npz files that runs_B.sh writes."""
import numpy as np, sys
D=sys.argv[1] if len(sys.argv)>1 else '.'
for tag,lab in (('er20_.1','0.3 ns spark, grid 0.25 mm'),('er20h125_.1','0.3 ns spark, grid 0.125 mm'),('er20wall_.1','0.3 ns spark, grid 0.5 mm, wider space (the highest run without a hand)'),('er20_.06','0.17 ns spark, grid 0.25 mm')):
    z=np.load(f'{D}/{tag}.npz'); t=z['t']; dt=t[1]-t[0]; g=np.abs(z['gap']); t0=t[np.argmax(g>.02*g.max())]; o=[]
    for w in (.3e-9,1e-9,3e-9,1e-8):
        n=int(round(w/dt)); c=np.concatenate([[0],np.cumsum(z['out'])*dt]); i=np.abs(c[n:]-c[:-n])/(n*dt)*1e3; k=i.argmax(); o.append(f'{w*1e9:g} ns average {i[k]:.3g} mA at {(k*dt+n*dt-t0)*1e9:.0f} ns')
    print(lab,'|',' | '.join(o))
