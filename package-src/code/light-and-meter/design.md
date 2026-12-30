# Two circuits for the wand: green light on the cup, voltmeter in the grip

Status: calculated and simulated. Nothing has been built or measured.

## 1. Verdict

| | Meets the rule? |
|---|---|
| Green light (circuit 1) | Yes, with one condition. No false green in any simulated single fault, except a loose lead at the hip with 120 pF or more of stray capacitance. |
| Grip meter (circuit 2) | Yes as a LOW / HIGH / NO PATH light, with the same condition and a new rule: LOW needs a contact check. No kilovolt readout. |

The condition: an open hip eyelet whose loose end happens to have about the capacitance of a suit looks like a suit to both circuits. False results with the eyelet open:

| Stray on the loose lead | Green alone | LOW alone | Both together |
|---|---|---|---|
| 5 to 60 pF | 0 of 2000 | 0 of 2000 | 0 of 2000 |
| 60 to 120 pF | 0 of 2000 | 0 of 2000 | 0 of 2000 |
| 120 to 150 pF | 11 of 1000 | 52 of 1000 | 9 of 1000 |
| 150 to 200 pF | 936 of 1000 | 954 of 1000 | 929 of 1000 |

"LOW alone" is the rate that governs the backup row "no green, but the meter shows LOW: climb".

The lead and joint alone are calculated at about 9 pF, so the condition is likely met for the lead. Lying flat on metal it is at most 95 pF by formula (`loose_lead.py`).

## 2. Circuit 1, green light (`circuit1-green-light.svg`)

In the path, unchanged: pad, bleeds, gas tubes, neon lamp. Added between the sense point and the shell:

- **Source.** A floating 40 V (two TMA 2415D in series, TPS7A4001-EP, AQY212EH switch) across R_inj = 100 k (two 200 k in parallel). R_inj is always in the drain return, so a dead source never opens the drain.
- **Sense.** R_s 100 k 0.1% with a BAS416 pair across it, 10 k, OPA189 gain 50, ADS1220 at 175 samples/s, MSP430FR5969-SP.
- **Flash pickup.** A photodiode beside the neon lamp, light only. It tells the fit when the lamp stepped the current.
- **Self-test before the push:** no wand, one pulse, expect no step; read back the 40 V; inject 16.5 nA through 200 M from a logic pin.
- **Outputs:** green, amber, tone. Each through two series switches, one of them driven by an AC-coupled heartbeat.

**Rule in the firmware.** Current under 200 nA. In a 1 s record with two pulses, fit offset, slope, the suit's own decay, the two step sizes and any lamp steps. Pass only if: both steps match a path of 1.7 to 7.5 gigaohm and each other within 30 percent; charge divided by 40 V (time constant times step current) is 150 to 650 pF; time constant 2.4 s or less; a fit with a non-decaying step (a leak) is at least 2 times worse; no sudden loss of current. If the 1 s record fails, try a 2 s pattern (for drifted paths). If another box was pulsing, pass twice. Rest 3 s after two failures.

## 3. Circuit 2, grip meter (`circuit2-grip-meter.svg`)

**Reference.** The electronics float with the wand, up to about 83 kV. There is no ground to measure against, so the meter cannot read volts. It reads the current down its own rod through 100 k, and infers that the suit is low from current times path resistance.

**Parts.** OPA2333A-EP, MSP430FR5969-SP and its 12 bit ADC, CD4053B, BAS416 clamps, two LS 14250 cells with a doubler (about 11 to 14.4 V, read back), red, amber and green LEDs (green AC-coupled). It shares no part with circuit 1.

**Rule.** HIGH above 170 nA. LOW only when the current is under 170 nA AND a contact check has passed since it was last high. Otherwise NO PATH. The check is either:

1. **Listening.** When the cup is pulsing, the meter does not pulse. It reads the cup's 40 V steps in its own current and checks charge divided by 40 V = 150 to 650 pF.
2. **Its own check.** After 1.2 s with no steps from anyone and 0.6 s of low current, it raises the lead node by the doubled cell voltage twice (12.5 V in the sim) and applies the same charge test. It stops at once if the cup starts.

A smooth fall alone is never enough. The LOW line is 170 nA, not 200, because at 5.5 gigaohm 200 nA means about 1.1 to 1.2 kV.

**Why this variant.** Compared in simulation (median / 99th percentile time to LOW, seconds):

| Case | Own check only, after the cup goes quiet | Listening, then own check |
|---|---|---|
| normal | 7.39 / 8.86 | 4.13 / 9.35 |
| plasma 155 nA | 7.30 / 16.30 | 5.18 / 15.79 |
| path 5.5 G | 10.64 / 21.14 (93% reach LOW) | 7.66 / 15.93 (96% reach LOW) |

(`compare.py`, `../results/light-and-meter-listening.txt`. A different random stream from `../results/light-and-meter.txt`, so the last figures differ a little. The 99th percentile moves by a few seconds between streams.)

If both pulse without regard to each other, the meter's check is blocked. The listening thresholds were tuned on this simulation, so treat the times as optimistic.

**The eyelet that breaks mid-drain** gave LOW in 999 of 1000 with up to 45.8 kV left. With a check required: 0 of 1000 at 5 to 60 and at 60 to 120 pF stray. At 150 to 200 pF it still fails (section 1).

**Independence.** In the listening mode the meter depends on the cup's 40 V source. A source reading high by itself cannot free a charged suit, since the path is good. With an open eyelet as well (two faults, 60 V, 60 to 120 pF) there was no green and no LOW in 1000.

## 3a. Surviving the drain, the lamp and the first nanoseconds (calculated, not simulated as circuits)

- **46 uA drain.** Unclamped, R_s would drop 4.6 V. The BAS416 pair holds it under 0.9 V (sheet: at most 0.9 V at 1 mA) and carries about 40 uA of a 200 mA rating. R_inj drops 4.6 V and takes 0.2 mW. The amplifier input sits behind 10 k with +/-2.5 V rails.
- **Lamp flashes.** The neon discharges its 4.7 nF capacitor in a loop inside the sense point, so that current does not cross R_s. R_s sees only the small step in the path current, which the flash pickup times.
- **First nanoseconds.** The field solvers did not record the current at the sense point, so **this is not established**. What is there: 100 nF across R_s (1 uC would raise it 10 V before the diodes act) and the diodes, rated 4 A for 1 us. Nanosecond ratings are not in the sheet. Layout inductance matters and nothing is laid out.
- **Meter.** The 46 uA passes through a CD4053B channel (sheet limit 10 mA) and R_s with its diodes. The lead node sits between the 0.6 G clip and the 1.2 G rod, so fast current reaches it only through stray capacitance. Not analyzed.
- **Meter switch levels.** At a 15 V supply the CD4053B needs 11 V for a high input, so a transistor level shifter sits between the 3 V controller and the switch.
- **Meter check voltage.** The doubler gives about 11 to 14.4 V, lower cold and loaded. The meter reads it through a divider and uses that value. The sim uses 12.5 V, with an 11 V case.

## 4. Error budget at 17 nA into 100 k (1.7 mV)

The test step is 40 V / 2.4 G = 16.7 nA, and the charge to find is 8 nC.

| Term | As current | Source |
|---|---|---|
| Resistor noise, 100 k, 233 K, 100 Hz | 3.6 pA rms | calculated |
| OPA189 noise, 0.1 uVpp | about 1 pA | datasheet |
| ADS1220, 11.9 uV rms after gain 50 | 2.4 pA rms | datasheet |
| OPA189 offset, 3 uV | 30 pA, removed by zeroing | datasheet |
| OPA189 bias, over the full temperature range | up to 10 nA, removed by zeroing | datasheet |
| Meter ADC step, 12 bit at gain 50 | about 30 pA rms | calculated |
| OPA2333A-EP offset and bias | about 0.1 and 0.2 nA, removed by zeroing | datasheet |
| Lead and hand motion | 0.3 nA rms | **assumed** |
| Plasma fluctuation | 0 to 2 percent of plasma current | **assumed** |
| Lander potential steps | up to 0.2 nC, 0.2 per second | **assumed** |

**Converter coupling and lander ripple (calculated, not in the sim).** The two source converters couple node M to their primary side through up to 200 pF (100 pF each, datasheet maximum). Behind the TPS7A4001-EP (65 dB rejection at 100 Hz), 1 V peak to peak of bus ripple becomes about 0.6 mV and drives about 35 pA. The converters' own switching current is not given in their sheet; the 100 nF across R_s (10 ms time constant) shunts it. That needs a bench check. The sim models lander potential only as random steps, not as a ripple waveform.

Used in the sim: white noise 85 pA rms (cup) and 30 pA (meter), gain and offset tolerances, 2 percent on each 40 V. Electronics noise is far below the signal. The assumed terms set the limit: at 10 percent plasma fluctuation green falls to 927 of 1000, at 3 nA motion to 936, with no false ones. The sim is 200 samples/s; the ADC is 175. There is no 60 Hz source, only DC lander ripple terms.

## 5. Times and availability

Median and 99th percentile, seconds after the push. "Both" means green and LOW.

| Case (110 kV unless said) | Green | LOW | Both by 6 / 10 / 15 / 20 s, of 1000 |
|---|---|---|---|
| normal | 4.12 / 4.88 | 4.13 / 8.80 | 929 / 995 / 999 / 1000 |
| plasma 28 | 4.17 / 4.85 | 4.19 / 8.89 | 930 / 997 / 1000 / 1000 |
| plasma 70 | 4.34 / 5.04 | 4.38 / 9.25 | 907 / 993 / 1000 / 1000 |
| plasma 137 | 4.75 / 5.51 | 4.89 / 13.88 | 819 / 966 / 992 / 999 |
| plasma 155 | 4.96 / 5.87 | 5.12 / 14.04 | 807 / 944 / 990 / 995 |
| path 5.5 G | 7.09 / 9.84 | 7.66 / 19.61 (954 reach it) | 28 / 762 / 927 / 945 |
| path 5.5 G, plasma 155 | 9.43 / 16.45 | 12.58 / 21.75 (691 reach it) | 0 / 119 / 460 / 640 |
| suit back at 0 to 500 V | 1.05 / 1.05 | 3.62 / 9.08 | 914 / 993 / 999 / 1000 |
| lamp dead | 4.11 / 4.74 | 4.11 / 4.81 | 990 / 1000 / 1000 / 1000 |
| cup box dead | none | 5.54 / 10.81 | LOW alone by 10 s: 979; by 15 s: 999 |
| meter dead | 4.11 / 4.75 | none | not applicable |
| cup pulsing forever, full suit | none | 4.14 / 5.51 | LOW alone by 10 s: 1000 |

Above the listed plasma: green / LOW reached, of 1000, is 1000 / 722 at 180 nA, 1000 / 694 at 190, 1000 / 356 at 200, 12 / 2 at 210, 0 / 0 at 250.

Green misses the count of six when the path has drifted to 5.5 G. Between about 170 and 200 nA of plasma the light can show green while the meter shows HIGH: do not climb. Over about 200 nA neither shows.

**Crew rule change proposed, not adopted in this version:** keep "count six, then green and LOW: climb". Change "not green by ten" to **"not both by twenty: other wand, other cup"**. Twenty rather than fifteen buys little in most cases (5.5 G: 927 to 945) and more in the worst (5.5 G with 155 nA plasma: 460 to 640). Even at twenty, 1 in 3 of that worst case waits. The table row "No green, but the meter fell from HIGH to LOW during a push: climb" is now backed by a contact check, not by the fall. The row "Green, and the meter is blank: green is enough" rests on the light alone.

## 6. Failures

"Sim" rows were simulated (rates in `../results/light-and-meter.txt`; zero in 1000 means under 0.3 percent at 95 percent, zero in 2000 under 0.15). "Arg" rows are reasoned from the circuit and not simulated.

| Fault | Crew sees | False green or LOW? | Basis |
|---|---|---|---|
| Hip eyelet open, stray under 120 pF | amber, NO PATH | no | sim |
| Hip eyelet open, stray over 120 pF | can show green, LOW or both | **yes** | sim |
| Eyelet opens during the drain | amber, NO PATH | no under 120 pF, **yes** near 200 pF | sim |
| Rod or pad connection open, or opens during the drain | amber, NO PATH | no | sim |
| Wand lifted at 1, 2 or 3 s | amber | no | sim |
| Contact bounce | green, sometimes late | no | sim |
| Cup R_s shorted, or its diode shorted | amber | no | sim |
| Cup R_s open | amber (diodes carry the drain) | no | arg |
| R_inj, one of two open | works | no | arg |
| R_inj shorted | amber, no step | no | arg |
| 40 V source, converter or switch dead | amber; meter still shows LOW | no | sim |
| Pulse switch stuck on | amber, no step | no | arg |
| 40 V regulator shorted, about 60 V | self-test readback fails | no while the path is good | arg, sim with eyelet |
| Amplifier or ADC dead or stuck | amber | no | arg |
| Cup controller stuck | dark (heartbeat stops) | no | arg |
| One output switch shorted | works | no | arg |
| Photodiode dead or noisy | late or no green | no | arg |
| Self-test resistor open or shorted | self-test fails or amber | no | arg |
| Neon lamp dead | green works | no | sim |
| Cup box unpowered | no light; meter shows LOW | no | sim |
| Meter R_s shorted | NO PATH | no | sim |
| Meter R_s open | HIGH or blank | no | arg |
| Meter check switch stuck to either side | LOW only by listening, or not at all | no | arg |
| Meter check switch open | drain goes through the clamps | no | arg |
| Meter doubler or clamp diode failed | NO PATH | no | arg |
| Meter regulator shorted | blank | no | arg |
| Meter controller stuck | green LED dark (AC-coupled) | no | arg |
| Meter cells flat or cold, heater failed | blank | no | arg |
| Meter dead altogether | green only | no | sim |
| Open path plus leak to the shell, 1 to 20 G (two faults) | green in 36 of 2000, LOW never | green alone yes, both no | sim |
| Controller running wrong code that still beats | anything | not covered | |

## 7. What the pair still cannot tell

- A loose conductor with a suit's capacitance from a suit. Both circuits use the same physics, so both are fooled together.
- The voltage. LOW means "current under 170 nA through a path assumed 2.4 to 5.5 G". There is no kilovolt readout: it would read up to 2.3 times low on a drifted path.
- A suit under about 150 pF from a bad path (100 pF: green 70 of 1000). Safe, but it holds the person outside.
- Charge on suit cloth or anything not joined to the hip eyelet.
- A charged suit behind an already broken path: it says NO PATH, never HIGH.

## 8. Size, mass, power, capacitance

- **Cup box:** board 100 x 60 mm, about 40 g (estimate). About 0.25 W idle and 0.65 W checking (estimate); two boxes, about 0.5 W idle. From the 28 V bus.
- **Grip meter:** potted cartridge 21 mm or less by about 100 mm behind the hand, about 80 g (estimate). Electronics a few mW, LEDs about 10 mW, heater 0.1 to 0.2 W (estimate, not designed). 7.2 V cells.
- **Capacitance at the grip** (axisymmetric field calculation, `cap.py`): cartridge behind the hand adds **+1.0 to 1.4 pF** to the lead node (from about 9 pF) and **+0.45 to 0.73 pF** to the hand. Under the hand it would add 7 to 9 pF, so it must sit behind. The node is behind the 1.2 G rod, so by argument it does not feed the first pulse. The field solvers have not been run with it.
- **Battery.** No cell found is rated near 55 K. LS 14250 is rated to 213 K, about half capacity at 233 K. Smallest change: a heater holding 233 K from the same cells, grip stowed warm. Eight hours at 0.2 W is 1.6 Wh of about 4.7 Wh at light load and less at heater load, so the margin is unproven.

## 9. Changes the design needs

1. Flash pickup photodiode in the lamp box.
2. R_inj in the drain return, and 100 nF across R_s.
3. Meter: contact check required for LOW; listening; LOW at 170 nA; no kilovolts; a level shifter and a check-voltage readback.
4. Lead ends at the back of the meter cartridge; cartridge potted (the lead's silicone there is replaced by a vacuum gap and 3.2 mm G-10, 27.5 kV steady; not checked for breakdown).
5. Heater in the grip.
6. Proposed, not adopted: twenty instead of ten in the crew rule.

## 10. Open

- Stray capacitance of what stays on the wand after a break. By formula a loose lead holds 59 to 95 pF, and 95 to 134 only if its whole length is wrapped in lander metal (`loose_lead.py`). Measure it. **This is the weakest safety assumption.**
- Motion and plasma noise are assumed: these set availability.
- Suit capacitance (200 pF) and path 2.4 to 5.5 G are taken from the spec.
- Parts not selected: photodiode, output switches, heater, +/-2.5 V regulators, doubler parts. Bare LS 14250 cell sheet not opened.
- Cold: TMA modules, AQY212EH, ADS1220, OPA189 and the green LED are rated 233 K at best; the MSP430 218 K. None is rated for 55 K.
- Radiation, EMC with the first pulse, and breakdown in the cartridge are not analyzed.
