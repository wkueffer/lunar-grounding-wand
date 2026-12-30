# How to take part

You do not need permission to copy, change, build or sell any of this. The licence allows it. Sending a change back here is different: this design is entered in NASA's Lunar Grounding Challenge, and the contest limits who may take part.

## Who can send a change

The entrant must have the right to use everything in the entry, and a team with an ineligible member is disqualified. So a pull request is accepted only from someone for whom all of this is true:

- 18 or older
- a citizen or permanent resident of the United States or another designated country (FAR 52.225-5), living in one, with the work done in one. The contest's page names India and China as not designated, and countries under US sanctions, such as Iran, as not eligible
- not a NASA employee, not working on this as part of a federal job, and not a judge or organizer of the challenge or their spouse, parent or child
- no money from a federal grant, cooperative agreement or contract in the work, its equipment or its materials
- the work is their own, or they have the right to share it, and it may be used in the entry under the contest's terms

The pull request form asks for each of these. The contest's own words are on the Rules tab of the [challenge page](https://work.crowdplat.com/challenge/lunar-grounding-challenge), and they decide if this page differs. If you work for another federal agency, ask its ethics office first.

If you do not meet them, you can still use the design, build on it in your own copy, and open an issue to report a mistake or ask a question. New design work, code and data come in only by pull request.

## The most useful things, in order

1. **Show that we are wrong.** Pick a claim from `package-src/pkgsrc/supplement/evidence-register.xlsx` or a question from the [open questions page](https://centradiant.space/lunar/grounding/open-questions), and open an issue with your calculation, run or source.
2. **Run a model of your own.** The set-up you need is on the [data page](https://centradiant.space/lunar/grounding/data). An answer from a program we did not write is worth more than another run of ours.
3. **Run a test.** The [experiments page](https://centradiant.space/lunar/grounding/experiments) gives steps, pass lines and safety limits. Send the raw data, photos of the set-up, and what went wrong. A failed test is as welcome as a passed one.
4. **Change the design.** Open an issue first if the change moves a main size or resistance, because those numbers live in several files (see "Change the design" in the README).
5. **Add another use** for the wand: see `USES.md`.

## Sending a change

Nobody but the owner can change `main`. Every change goes through a branch and a pull request, and Walter Kueffer approves each one before it is merged.

1. Make a branch: in your own fork, or in this repository if you have been given access. Keep one idea in each.
2. Say how you know each new number: calculated, simulated, published (with a link and a page) or measured (with the raw data).
3. Run `python3 package-src/code/reproduce.py`. If a figure changes on purpose, say which and why.
4. Open a pull request to `main` and tick every contest rule in the form. Two checks run: the contest rules, and the numbers.
5. Wait for the owner's approval. A new commit after that needs a new approval.

- Never write that something was measured unless you measured it.
- Name everything that came from someone else, and any AI tool you used. The entry has to disclose AI use, and the entrant has to hold the rights to all of it.
- No confidential or export-controlled material, and no copies of papers or standards: link to them.
- Your contribution is shared under the licences in `NOTICE`, and you keep the credit for it.

## The contest entry is separate

Walter Kueffer enters the challenge with this design. The entry closes January 15, 2027.

- Opening an issue or a pull request does not make you a member of the entry, and gives no share in a prize.
- Only members of the registered team change the entry's own files, in `submission/` and `entry-src/`.
- Outside work stays out of the entry until the organizers have said how it may be used. If it goes in, it is credited there.
- Do not post contest meeting links or other registrant-only material here.

## Safety

High voltage kills, and 110,000 volts in vacuum can also make X-rays. Nothing here is a tested procedure. Do not work above 50 volts unless someone who knows high voltage is with you. Our own bench plan stops at 5,000 volts, in a closed box with a lid switch, with a second person present and nobody holding the wand while it is live. The one exception is the [Van de Graaff test](experiments/van-de-graaff), which goes to 24,000 volts under its own safety rules, with a person who works with high voltage in charge. The full 110,000 volts belongs in a laboratory set up for it.
