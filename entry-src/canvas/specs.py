import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
from r3 import *
m=open(ROOT_+'/cad/out/mass.txt').read()
MASS=[float(re.search(p+r'\s+([0-9.]+)',m).group(1)) for p in ('subtotal','with 20 percent growth')]
W,H=1800,1260
ROWS=[
('Drain the suit','110 kV across a 200 pF suit, 1.21 J, to an about +100 V lander','2.4 gigaohms from hip clip to cup: 0.6 clip sleeve, 1.2 rod, 0.6 post. Time constant 0.48 s. Down to 100 V in about 4.0 s.','Circuit model'),
('Peak current, first jolt','1.0 mA at most, 0.2 mA target','Declared peak 0.24 mA into the palm of the glove: the highest of 8 runs for an assumed 0.3 ns spark. Over the suit, up to 0.16 mA. A 0.085 ns spark gives up to 2.5 mA, over the limit.','Two field models, 1 ns average. Spark speed must be measured'),
('Steady current','Same limits','0.046 mA at 110 kV, 0.063 mA at 150 kV. One shorted or open part: under 0.1 mA. Cracked lead, mouth arc, or rod and post both bridged: 0.18 mA.','Calculated'),
('Arc','Never on the suit or astronaut','The spark is meant to happen at the pad, 37 cm deep in a lined cup, 0.75 m from the glove.','Design. Must be tested'),
('Time','30 s','Drain 4.0 s. If the path drifts to 5.5 gigaohms: 8.8 s. Drift, a dead lamp and one bleed open together: 18.6 s. Plasma current left out. Whole crew sequence: 35 to 40 s on average, 17 low, 75 high.','Drain: circuit model. Crew: estimate'),
('Knowing it is done','Our choice: under about 500 V, 25 microjoules','Green light and tone at about 4 s, once the path current has nearly stopped and a 40 V pulse finds the suit. A voltmeter in the grip must agree. Lamp runs on the discharge; last blink 2.4 s.','Circuit model; light and meter simulated, not built. Lamp, band and click do not prove the suit is safe'),
('After the drain','Recharging by plasma is expected','Wand seated: about 95 V at 28 nA, about 450 V at 155 nA. Rail: 17 V and 93 V, if glove to suit conductor is 100 kilohm to 40 megohm. An insulating glove gets no help.','Calculated'),
('Suit','No harm or change','A metal jaw clips to a bare hip eyelet joined to the inner conductor of the suit. Charge on the insulating outer fabric is not drained.','Assumption'),
('Mass','Under 20 kg',f'About {MASS[0]:.1f} kg for the two-crew system, about {MASS[1]:.1f} kg with 20 percent growth.','CAD volumes and allowances, foam density assumed'),
('Lander power','40 W at most','Discharge 0 W. Everything including lander heaters: 33 W idle, 36 W active, capped at 40 W. Without heaters: 0.5 W and 3 W.','Estimate'),
('Temperature','55 to 238 K','Lander parts heated to 233 K, switched on 12 h ahead. The lead is unproven below 208 K, and the resistive tip and pad have no cold data.','Must be tested'),
('Lunar dust','0.02 to 10 micrometers','Dust petals, mouth pointing 10 to 20 degrees down, flap over each wand, contact check.','Must be tested'),
('Gravity','0.165 g','Nothing relies on weight.','Design'),
('Reuse','4 EVAs in 10 days','8 drains for two crew, 16 insertions with a check push, 32 with margin. No consumables.','Calculated. Wear not tested')]
b=f'<h1 style="position: absolute; left: 64px; top: 40px; width: 1600px; margin: 0; font-family: {HEAD}; font-size: 52px; line-height: 1.1; font-weight: 700; color: {K}">What is asked, and what the design gives</h1>'
b+=T(64,104,1672,'Nothing has been built or tested, and all figures are calculated, estimated or assumed. The right column says which.',21,M)
th=lambda t,w: f'<th scope="col" style="text-align: left; padding: 0 20px 10px 0; width: {w}%; font-family: {HEAD}; font-size: 24px; font-weight: 700; color: {K}">{t}</th>'
td=lambda t,c,s=19: f'<td style="padding: 12px 20px 12px 0; vertical-align: top; border-top: 1px solid #C3CDD7; font-size: {s}px; line-height: 1.36; color: {c}">{t}</td>'
b+=f'<div style="position: absolute; left: 64px; top: 160px; width: 1672px"><table style="width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 0"><caption style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%)">Each requirement, the design value that answers it, and how the value was obtained</caption><thead><tr>{th("Subject",15)}{th("Requirement",18)}{th("Design value",50)}{th("Basis",17)}</tr></thead><tbody>'
for n,ask,val,basis in ROWS:
    b+=f'<tr><th scope="row" style="text-align: left; padding: 12px 20px 12px 0; vertical-align: top; border-top: 1px solid #C3CDD7; font-size: 20px; line-height: 1.3; font-weight: 600; color: {K}">{n}</th>{td(ask,M)}{td(val,K)}{td(basis,M,17)}</tr>'
b+='</tbody></table></div>'
board('Specs','What is asked, and what the design gives',W,H,b,PAPER)
