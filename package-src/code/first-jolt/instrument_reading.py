"""What different instruments would read of the palm current in the declared case.
Needs waveforms saved by runs_foam.sh with SAVE set (B) or SAVE=1 (A). python3 instrument_reading.py file.npz ..."""
import numpy as np, os, sys
from scipy.ndimage import gaussian_filter1d
from scipy.signal import lfilter
print('current into the palm, declared case (0.3 ns spark, foam 0.2 S/m), mA')
for f in sys.argv[1:]:
    d = np.load(f); dt = d['t'][1]-d['t'][0]; x = d['palm']*1e3; q = np.cumsum(x)*dt*1e9
    box = lambda T: np.abs(np.convolve(x, np.ones(int(round(T/dt)))/int(round(T/dt)), 'valid')).max()
    def pole(fc): a = 1-np.exp(-2*np.pi*fc*dt); return np.abs(lfilter([a], [1, a-1], x)).max()
    gauss = lambda fc: np.abs(gaussian_filter1d(x, .1325/fc/dt)).max()
    X = np.abs(np.fft.rfft(x, 1 << 17))**2; fr = np.fft.rfftfreq(1 << 17, dt)/1e9; c = np.cumsum(X)/X.sum()
    print(f"{os.path.basename(f)[:-4]}: no averaging {np.abs(x).max():.2f} | 0.3 ns average {box(.3e-9):.2f} | 1 ns average {box(1e-9):.3f} | 1 GHz Gaussian {gauss(1e9):.2f} | "
          f"2 GHz single pole {pole(2e9):.2f}, Gaussian {gauss(2e9):.2f} | 350 MHz single pole {pole(.35e9):.2f}, Gaussian {gauss(.35e9):.3f} | time over 1 mA {(np.abs(x) > 1).sum()*dt*1e9:.2f} ns | largest charge moved {np.abs(q).max():.2f} pC | "
          f"energy 5 to 95 percent from {fr[np.searchsorted(c, .05)]:.1f} to {fr[np.searchsorted(c, .95)]:.1f} GHz")
