"""Heater budget at a 233 K setpoint with everything (heaters, light, tone, check) held under 40 W. Hand calculation, same method as heater.py."""
import math,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import heater as H
H.A_shell=math.pi*0.127*(0.6096-0.060)+math.pi*0.127**2/4; H.A_collar=math.pi*0.195*0.120
for T in (223,233,243):
    s,c,a,g,cup,box=H.budget(T,55,'mli','petals'); s2,c2,a2,g2,cup2,box2=H.budget(T,55,'mli','open')
    tot=2*(cup+box); print(T,'K: petals',round(tot,1),'W, petals torn away',round(2*(cup2+box2),1),'W')
    for P in (36.5,):                                   # what a 40 W cap leaves for heat during the 3 W active draw plus margin
        t=0;Tn=55.;dt=60.
        # masses per cup from the solid models: 1.75 kg aluminum tube, plate and clips assumed 2.0; plastics, foam and boards 1.0; box 0.1 + 0.15
        while Tn<T and t<3e6:
            C=2*(2.0+.1)*H.cp(Tn)+2*(1.0+.15)*800
            _,_,_,_,cu,bo=H.budget(Tn,55,'mli','petals'); Tn+=(P-2*(cu+bo))*dt/C; t+=dt
        print('   warm up from 55 K at',P,'W total:',round(t/3600,1),'h')
