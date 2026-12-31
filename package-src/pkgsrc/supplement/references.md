# References

What each source says, where to find it, and what it does not show. No copies are included: follow the links. "Read" says how much of it was read. The entry's own PDFs number their references separately.

## Contest

**R01. CrowdPlat, Lunar Grounding Challenge, challenge page, 2026.** https://work.crowdplat.com/challenge/lunar-grounding-challenge
- Used for: All documents. Where: Requirement list. Read: full page.
- Says: Sets 100 kV or more, 200 pF, 1.0 mA at most, 0.2 mA target, 30 s, 55 to 238 K (as -361 to -31 F), 0.165 g, dust 0.02 to 10 micrometers.
- Does not show: That a suit really reaches 100 kV.

## Sparks and surfaces

**R02. Isa, Lee, Jalufka and von Baeyer, An experimental investigation of electric flashover across solid insulators in vacuum, NASA CR-175379 (the scan reads CR-175375), 1984.** https://ntrs.nasa.gov/citations/19840009410
- Used for: Spark speed; low end of the mouth margin. Where: PDF page 9 (0.2 ns); pages 11 and 12 (81 kV, 14 A); page 28 (47.6 kV and 102 kV). Read: full text.
- Says: At 81 kV a spark along 1 cm of Plexiglas lit its channel within 0.2 ns. One 1 cm piece flashed over half the time at 47.6 kV; two others held to 102 kV.
- Does not show: A current rise time: 0.2 ns is when light appears. A 6 kilohm resistor limited the current. Not our gap, plastic or voltage.

**R03. Watson, Caporaso, Sampayan, Sanders and Krogh, DC characterization of high gradient multilayer insulators, LLNL UCRL-CONF-212635, 2005.** https://www.osti.gov/servlets/purl/877897
- Used for: Flashover margins for rod, post and mouth. Where: PDF page 3 (length), page 4 (table). Read: full text.
- Says: 30 mm of PEEK flashed over at 125 kV in vacuum, 15 mm at 90 kV. Small discharges began at 60 to 95 kV. Voltage does not rise in proportion to length.
- Does not show: A square root law (our assumption from two lengths), glass-epoxy, dust, cold, pulses, or anything near 147 mm.

**R04. NASA-HDBK-4002B, Mitigating in-space charging effects, 2022.** https://standards.nasa.gov/standard/NASA/NASA-HDBK-4002
- Used for: 1 MV/m screening field; how fast sunlit metal sheds charge. Where: PDF page 33 (field), page 132, Table 12 (photoelectrons). Read: full text.
- Says: Below about 1 MV/m a discharge is very unlikely. Sunlit metal gives about 2 nA per square centimeter.
- Does not show: That a gloved hand beside a wand is safe at 1 MV/m. It is written for spacecraft parts.

**R05. Shipman, Calatroni, Jones and Wuensch, Measurement of the dynamic response of the CERN DC spark system, 2012.** https://arxiv.org/abs/1206.0573
- Used for: Background on spark speed; not cited in the entry. Where: PDF page 3. Read: full text.
- Says: A vacuum spark between metals rose in 12 ns, an upper bound set by the test circuit.
- Does not show: How fast ours would be.

**R31. Litvinov, Mesyats and Proskurovskii, Field emission and explosive electron emission processes in vacuum discharges, Sov. Phys. Usp. 26(2), 1983.** https://ufn.ru/ufn83/ufn83_2/ufn832c.pdf
- Used for: The published spark law in both field programs. Where: Pages 148 and 149, equations 4.4 and 4.5 (PDF page 12). Read: pages 145 to 150.
- Says: Gives the current in an open vacuum gap from the voltage, the gap and the speed of the plasma that crosses it, 1 to 3 million cm/s.
- Does not show: Our case. Its electrodes are bare metal, and its timed tests, 40 to 164 kV, rose over tens of nanoseconds because their circuits fed large currents. Our pulse is over far earlier in the growth of the spark.

**R34. Dunham, DC/RF injectors, chapter 4 of An Engineering Guide to Photoinjectors, Rao and Dowell, editors, 2014.** https://arxiv.org/abs/1403.7539
- Used for: Smallest gap considered. Where: Page 127, Figure 4.14. Read: pages used.
- Says: Compiled data from several authors: breakdown near 60 kV at a 1 mm gap, 110 kV at 3 mm and 230 kV at 10 mm.
- Does not show: A resistive or carbon-loaded tip, or a gap that closes while charged. The points are read from a chart.

## Resistors

**R06. Bagby and others, Breakdown voltage of metal-oxide resistors in liquid argon, J. Instrum. 9 T11004, 2014.** https://arxiv.org/abs/1408.4013
- Used for: Resistors over their rating at contact; change in the cold. Where: PDF page 5, Table 1; pages 7 to 9. Read: full text.
- Says: Of 100 Slim-Mox parts (1 gigaohm, 10 kV) the weakest broke at 32 kV, the mean at 67.5 kV, in pulses of about 3 s. Fifty parts read 6.9 percent higher at 87 K.
- Does not show: Our larger parts, vacuum or dust. 3.2 times rating is where one broke, not what it held.

**R07. Carpenter and others, Correcting impedance measurements for background parasitics to characterize circuit components in cryogenic environments, 2025.** https://arxiv.org/abs/2506.12268
- Used for: Change in the cold. Where: PDF page 9, Table IV. Read: full text.
- Says: Four 100 megohm chips rose 38 to 54 percent at 12 K.
- Does not show: Our part type; these are small chips at about 1 V.

**R08. Ohmite, Slim-Mox precision thick film resistors, datasheet.** https://docs.rs-online.com/930e/A700000015232123.pdf
- Used for: Ratings, capacitance, temperature floor, terminal solder. Where: Page 1, series table and footnote. Read: datasheet.
- Says: SM108: 20 kV, 2.5 W, 0.60 pF, down to -55 C (218 K). Terminals use solder that is 96 percent tin.
- Does not show: 15.8 kV is not printed: it is the 2.5 W limit at 100 megohm. No vacuum, pulse or colder data.

## Foam

**R09. Emerson and Cuming, Eccosorb LS, datasheet, 2002 (now Laird).** https://www.rf-microwave.com/resources/products_attachments/5a4387325f6e1.pdf
- Used for: Foam conductivity 0.2 S/m and permittivity 1.55; use at 233 K. Where: PDF page 1 (temperature), page 3 (LS-18 plot). Read: datasheet.
- Says: Plot reads about 0.19 to 0.28 S/m from 3 to 10 GHz, by eye. The newer Laird sheet (RFP-DS-LS 070116, page 1, https://www.laird.com/sites/default/files/2021-01/RFP-DS-LS%2018062020.pdf) prints attenuation and impedance instead. Worked back at 3 GHz with code/first-jolt/foam_maker.py they give LS-16 0.11 S/m and permittivity 1.5, LS-18 0.26 and 1.4, LS-20 0.37 and 1.5. The plots put LS-20 near 0.23 and 3, so the two disagree. This is our reading: the same sum gives an impossible permittivity for LS-22. Service range -70 to 93 C. An optional coat stops carbon fallout.
- Does not show: Anything below 2 GHz, where much of a 0.3 ns spark lies. Vacuum or outgassing. Newer sheets give no low limit.

**R10. NASA Goddard, Outgassing database user guide.** https://etd.gsfc.nasa.gov/capabilities/outgassing-database/user-guide/
- Used for: Planned foam test; not cited in the entry. Where: Web page. Read: page extract.
- Says: Screening values: total loss 1.0 percent or less, condensables 0.10 percent or less, after 24 h at 125 C.
- Does not show: That our foam passes.

## Plasma and charging

**R11. NASA SLS-SPEC-159 Rev I, Design specification for natural environments (DSNE), 2021.** https://ntrs.nasa.gov/citations/20210024522
- Used for: Plasma currents of 28, 70, 137 and 155 nA; what a shaded suit settles at, up to 420 V. Where: Page 263, Table 3.4.3-1; page 261 (where rows apply); page 265 (ground potential). Read: full text.
- Says: Gives densities and temperatures. The wake rows also apply to deep shadow. Ground just past the sunset line can be far stronger.
- Does not show: A current on a suit. That is ours, with 2 square meters of area assumed. Shadowed ground is listed at -100 to -4,500 V, far under 100 kV.

**R12. Jackson, Farrell, Killen, Delory, Halekas and Stubbs, The discharging of roving objects in the lunar polar regions, J. Spacecraft and Rockets 48(4), 2011.** https://ntrs.nasa.gov/citations/20120012578
- Used for: Comparison for suit capacitance and area. Where: Preprint pages 6 and 7. Read: full text.
- Says: Models an astronaut as about 100 pF with about 12 square meters collecting plasma. Walking charges a suit to some kilovolts.
- Does not show: Our values: it uses half the capacitance and six times the area, which would raise our floor.

**R13. Chou, Wang, Yu and Wang, Laboratory experiments on dusty spacesuit charging and arcing in plasma, IEEE Trans. Plasma Sci. 47(8), 3898, 2019.** https://doi.org/10.1109/tps.2019.2922243
- Used for: Dusty suit fabric arcs in plasma. Where: Abstract. Read: abstract only.
- Says: Dust raised charging and arcing on suit fabric.
- Does not show: Anything about our cup.

## People

**R14. NASA-STD-3001 Volume 2 Rev F, Human-system standard.** https://standards.nasa.gov/system/files/tmp/NASA-STD-3001%20Vol%202%20Rev%20F.pdf
- Used for: Comparison for 0.2 mA and 1.0 mA. Where: PDF pages 172 and 173, sections 9019 to 9021. Read: full text.
- Says: Nominal contact 0.4 mA DC, 0.2 mA AC. Startle limit 2 mA DC, 0.5 mA AC.
- Does not show: 1.0 mA itself, or any limit for a pulse lasting nanoseconds.

**R15. Campbell, Buhler, Toth and Abney, Electrostatic discharge hazard in spacesuits, ICES-2024-475, 2024.** https://ntrs.nasa.gov/citations/20240008674
- Used for: Oxygen risk R18. Where: Slides 3, 5 and 9. Read: full text.
- Says: About 1 mJ can be felt. Cotton lit at 9 to 20 mJ in oxygen at 16.5 psia and not at up to 170 mJ at 6.2 psia.
- Does not show: Outer suit fabric or a lander cabin.

**R16. NASA, Apollo 15 Time and Motion Study, 1972.** https://ntrs.nasa.gov/citations/19730008096
- Used for: Crew time may run long. Where: PDF page 7. Read: full text.
- Says: Tasks took about 40 percent longer on the Moon than in the last training run.
- Does not show: Any time for a wand or cup.

**R17. NASA, Apollo 16 Time and Motion Study, 1972.** https://ntrs.nasa.gov/citations/19730008098
- Used for: Crew time may run long. Where: PDF page 7. Read: full text.
- Says: The same tasks took about 70 percent longer.
- Does not show: Any time for a wand or cup.

**R18. NASA EVA-EXP-0070 Rev D, Human Landing System EVA compatibility, 2023.** https://ntrs.nasa.gov/citations/20230004284
- Used for: Yardstick for push force and one-hand use; not cited in the entry. Where: PDF pages 42, 45 and 71. Read: full text.
- Says: Hand tools must work one-handed. Repeated actuation 89 N at most.
- Does not show: A rule for a worn wand.

**R32. NASA, Physiological effects of electrical shock, technical brief OCHMO-TB-021 Rev B, 2023.** https://www.nasa.gov/sites/default/files/atoms/files/electrical_shock_technical_brief_ochmo.pdf
- Used for: Where the startle limit comes from. Where: Page 4. Read: full text.
- Says: Startle is defined as current just enough to make a muscle contract without intent. The limits follow IEC TR 60479-5, Table 1.
- Does not show: Anything about short pulses, or an averaging window.

**R35. IEC 61000-4-2:2008, Electromagnetic compatibility, electrostatic discharge immunity test.** https://www.itu.int/en/ITU-D/Technology/Documents/Events2016/CI_Training_ARB_Tunis_April16/Session8/IEC_61000-4-2_2008.pdf
- Used for: What a 2 GHz instrument would read of the first pulse. Where: PDF pages 38 and 53. Read: pages used.
- Says: Asks for an oscilloscope of at least 2 GHz to check the current of a contact discharge.
- Does not show: Any limit for a person. It tests equipment, not suits.

**R33. Hennings, Frahm, Petrini, Andersen, Arendt-Nielsen and Morch, Membrane properties in small cutaneous nerve fibers in humans, Muscle and Nerve 55(2), 195 to 201, 2017.** https://doi.org/10.1002/mus.25234
- Used for: Reason for averaging the first pulse. Where: Accepted copy, PDF pages 3, 9 and 11. Read: full text.
- Says: Large skin nerve fibers have a time constant of 0.58 ms. The charge needed to excite a nerve grows in a straight line with pulse length (Weiss law), so for very short pulses it is nearly constant.
- Does not show: Pulses under 0.05 ms, whole-body current, or that 1 ns is the right window.

## Cold

**R19. Wang, Bailey, Song, Huang and Yang, Evaluating the potential of thermoplastic polymers for cryogenic sealing applications, 2024.** https://arxiv.org/abs/2406.01165
- Used for: PEEK at 20 K. Where: PDF page 10, Tables 2 and 3; page 14. Read: full text.
- Says: PEEK keeps useful strength at 20 K. PEEK and PTFE both fail at about 2.4 percent strain there.
- Does not show: Glass-epoxy, polyimide, or any electrical property.

**R20. Tobler, Materials for cryogenic wind tunnel testing, NBSIR 79-1624, 1980.** https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir79-1624.pdf
- Used for: Glass-epoxy shrinkage. Where: PDF page 96, Table 9.3. Read: full text.
- Says: G-10CR shrinks 0.24 percent along the weave and 0.73 percent through it from 293 to 75 K.
- Does not show: Anything below 75 K, or strength. It advises against ordinary laminates for highly stressed cold parts.

**R21. NIST, Cryogenic material properties: 6061-T6, Teflon, G-10CR.** https://trc.nist.gov/cryogenics/materials/6061%20Aluminum/6061_T6Aluminum_rev.htm
- Used for: Cold clearances; not cited in the entry. Where: Coefficient tables. Read: page extract.
- Says: Aluminum shrinks about 0.4 percent and PTFE about 2.0 percent from 293 to 55 K.
- Does not show: Strength.

**R22. Kirschman, Sokolowski and Kolawa, Die attachment for -120 C to +20 C thermal cycling of microelectronics for future Mars rovers, NASA/JPL, 1999.** https://ntrs.nasa.gov/citations/20000056903
- Used for: Crimped joints, not soldered. Where: PDF page 2. Read: full text.
- Says: Tin-rich solder turns brittle somewhere below about -50 to -150 C.
- Does not show: The 96 percent tin solder already on our resistors (R08).

**R23. Daburn, 2637 flexible high voltage silicone rubber lead wire, datasheet.** http://www.daburn.com/specs/2637_Spec_Sheet_Rev_B.pdf
- Used for: Lead unproven below 208 K. Where: Page 1. Read: datasheet.
- Says: Rated -65 to 165 C and 60 to 120 kV DC.
- Does not show: A carbon core: this wire is copper.

**R24. Colozza, Cold bend testing of wire and cable at liquid nitrogen temperature, NASA/CR-2010-216086, 2010.** https://ntrs.nasa.gov/citations/20100008936
- Used for: Cold bend risk; not cited in the entry. Where: PDF pages 11 and 22. Read: full text.
- Says: Silicone wires stayed flexible near 77 K, but thick insulation needed 20 to 40 times the force.
- Does not show: A lead as thick as ours, or its voltage strength after bending.

## Lamp

**R25. Visual Communications Company, Neon indicator lamps, datasheet, 2017.** https://vcc.co/wp-content/uploads/products/A1A/datasheet/NeonLampsRev3.pdf
- Used for: Lamp strike voltage; not cited in the entry. Where: Page 1, row A1A. Read: datasheet.
- Says: A1A strikes at 95 V DC or less.
- Does not show: A minimum, a go-out voltage, or cold and dark behavior.

**R26. Glow lamp specifications, maker booklet, hosted copy.** https://w140.com/tekwiki/images/e/e6/Neon_lamp_specifications.pdf
- Used for: Neon can start late in the dark; not cited in the entry. Where: PDF page 25. Read: booklet.
- Says: Lamps are not advised below -60 F (222 K). Darkness can raise the starting voltage.
- Does not show: Our lamp: other types, long out of print.

## Dust

**R27. Winterhalter and others, Lunar dust and its impact on human exploration, NASA/TM-2020-5008219, 2020.** https://ntrs.nasa.gov/citations/20205008219
- Used for: Background on dust; not cited in the entry. Where: PDF pages 11, 15, 31 and 32. Read: full text.
- Says: Dust stuck to every Apollo material. Adhesion is poorly understood and dust likely raises arcing on suits.
- Does not show: Adhesion to our surfaces, or flashover at 100 kV.

## Bonding

**R28. NASA-STD-4003A, Electrical bonding.** https://standards.nasa.gov/standard/NASA/NASA-STD-4003
- Used for: Comparison; not cited in the entry. Where: PDF pages 22 and 43. Read: full text.
- Says: Hardware static bonds are 1 ohm or less. 10 to 100 kilohm usually works for static.
- Does not show: Gigaohm paths, or a person in the path.

## Earlier ideas

**R29. Unpatentable.org, Diffusive charge-cloaking emitter staff for arc-starved grounding of lunar spacesuits, defensive publication, December 10, 2026.** https://unpatentable.org/innovation/diffusive-charge-cloaking-emitter-staff-for-arc-starved-grounding-of-lunar-spacesuits/
- Used for: What is not new in our design. Where: Whole page. Read: full page.
- Says: Publishes a resistive staff, a cup on the lander and a lamp driven by the discharge.
- Does not show: An absorber lining around the first spark (none found in it).

**R30. The Charge Staircase: lunar suit discharge in 12 seconds, Zenodo 25576804, December 2026.** https://zenodo.org/records/25576804
- Used for: What is not new in our design. Where: Whole record. Read: full text.
- Says: A concept for this challenge with resistance on both sides of first contact and a recessed cup.
- Does not show: An absorber lining (none found in it).
