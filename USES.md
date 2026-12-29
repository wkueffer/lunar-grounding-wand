# Other jobs the wand might do

**These are ideas, not part of the contest entry.** They rest on a short search and rough sums. None has been designed, simulated or tested.

The short answer: the wand is built for one job. Its 2.4 gigaohms protect a charged suit, and the same resistance rules it out for most other work. The most useful extra needs no change to the wand at all.

## Two worth trying

### 1. Record every drain

We found no measurement of how strongly a suit charges on the Moon. The lamp box on the lander already sees every drain. Each lamp flash passes about 0.14 microcoulombs, so a full 110,000 volt drain gives about 150 flashes. A small counter and clock in the box could estimate how much charge each suit carried and what voltage it started at.

- **What changes:** the lamp box only. The wand and the cup stay as they are.
- **What it would give:** a rough charge measurement from every moonwalk.
- **Hard part:** plasma around the suit and the spread between lamps blur the count. The counter must not be able to open or load the drain.

### 2. Suit to rover, before touching it

One [published model](https://ntrs.nasa.gov/api/citations/20120012578/downloads/20120012578.pdf) has an astronaut walking in a shadowed crater reach about -2,000 volts in about 30 seconds. At that voltage the wand alone would drain the suit in about a second, at about a millionth of an amp.

- **What changes:** the rover needs a resistive pad with no bare metal, joined to its frame.
- **Hard part:** without the cup nothing softens the first pulse, and there is no lamp to show that it worked. We have not modeled it. It must never be used this way near 110,000 volts.

A charged rover arriving at a lander could use the existing cup, with a wand on a mount or an arm. That is not modeled either.

## Why the others do not fit

| Idea | Why not this wand | What would fit |
|---|---|---|
| Mars suits and rovers | Mars has thin gas, which sparks over at a far lower voltage: [about 2,800 volts across 10 cm](https://ntrs.nasa.gov/api/citations/20110014016/downloads/20110014016.pdf). | A different, shorter tool made for discharge in gas |
| Spacecraft docking and servicing | The need is real: a [NASA handbook](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/2022-06-07-NASA-HDBK-4002B-Approved.pdf) has a simple example of 5,000 to 10,000 volts in high orbit. But it needs a fixture on the vehicle, and [whiskers joined through resistors](https://patents.google.com/patent/US10850871B2/en) already exist. | A resistive bumper or whisker |
| Spacewalks in low orbit | The concern there is tens of volts with a lot of plasma. Our resistance passes 25 billionths of an amp at 45 volts, far too little. | The station's own [plasma contactors](https://ntrs.nasa.gov/api/citations/20200001609/downloads/20200001609.pdf) |
| Helicopter hoists | One [patent](https://patents.google.com/patent/US4886221A/en) quotes 70 millionths of an amp of charging. Through our wand that would leave the hook at 126,000 volts. | A metal discharge cable or pole |
| Fuel handling | [Industry practice](https://law.resource.org/pub/us/cfr/ibr/002/api.2003.1998.pdf) calls up to 1 megohm adequate for static. We have 1,800 times that without the cup. | An ordinary bonding strap |
| Draining large capacitors | A capacitor bank of a few microfarads would take hours. | A [discharge stick](https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Phenix_Discharge_and_Grounding_Sticks_Data_Sheet.pdf) with a far lower resistance |
| Testing a joint or a ground wire | A 1 ohm joint cannot be seen behind 1.8 billion ohms. | An ohmmeter |
| Probing the lunar soil at a distance | The tip is a thin soft cap. The wand bends 36 mm under a 10 newton side push and buckles near 150 newtons, and an Apollo probe was pushed with [up to 215](https://pds-geosciences.wustl.edu/lunar/urn-nasa-pds-apollodoc/document_a16/instruments/a16l_lsrp.txt). Dust on the rod also weakens its insulation. | A separate probe. A mission to Mars used [needle electrodes](https://ntrs.nasa.gov/api/citations/20090033138/downloads/20090033138.pdf) to measure soil conductivity |
| Reading the charge on dust or soil | Dry lunar soil hardly conducts, so a touch reads only the spot under the tip. | A [sensor that does not touch](https://ntrs.nasa.gov/api/citations/20220007230/downloads/FinalManuscript-Electrostatic%20charging%20of%20the%20lunar%20surface-ICES%202022.pdf) |

Not looked at properly: cleanrooms, hospitals, explosives handling.

## One handle, several heads?

We looked at a common rod with swappable tips: grounding, voltmeter, soil probe. We advise against it. Every joint in the rod is a place where a spark can run along the surface, and a spark that skips the whole rod is the worst fault in the design. A metal probe near the tip makes the first pulse larger. Soil puts dust on the insulation. And someone could fit the wrong head before a drain.

If a probe is wanted, share the grip and the clip, and give it a rod of its own.

## Add one

Open an issue with the job, the voltage, the capacitance (or the size of the object), and the current that is safe. With those four, `package-src/code/circuit/drain_split.py` gives a first answer in seconds.
