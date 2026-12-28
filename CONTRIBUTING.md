# How to take part

You do not need permission to copy, change, build or sell any of this. The licence allows it. If you want to help this version get better, here is what is useful.

## The most useful things, in order

1. **Show that we are wrong.** Pick a claim from `package-src/pkgsrc/supplement/evidence-register.xlsx` or a question from the [open questions page](https://centradiant.space/lunar/grounding/open-questions), and open an issue with your calculation, run or source.
2. **Run a model of your own.** The set-up you need is on the [data page](https://centradiant.space/lunar/grounding/data). An answer from a program we did not write is worth more than another run of ours.
3. **Run a test.** The [experiments page](https://centradiant.space/lunar/grounding/experiments) gives steps, pass lines and safety limits. Send the raw data, photos of the set-up, and what went wrong. A failed test is as welcome as a passed one.
4. **Change the design.** Open an issue first if it moves a main size or resistance, because those numbers live in several files (see "Change the design" in the README).
5. **Add another use** for the wand: see `USES.md`.

## Sending a change

- Fork, branch, open a pull request. Keep one idea in each.
- Say how you know each new number: calculated, simulated, published (with a link and a page) or measured (with the raw data).
- Run `python3 package-src/code/reproduce.py`. If a figure changes on purpose, say which and why.
- Never write that something was measured unless you measured it.
- Send only your own work, or work whose licence lets you share it. No confidential or export-controlled material, and no copies of papers or standards: link to them.
- Your contribution is shared under the licences in `NOTICE`, and you keep the credit for it.

## The contest entry is separate

Walter Kueffer enters NASA's Lunar Grounding Challenge with this design. The entry closes January 15, 2027.

- Opening an issue or a pull request does not make you a member of the entry, and gives no share in a prize.
- The rules say the entrant must have the right to use everything in the entry, and they limit who may be on a team. So outside work stays out of the files in `submission/` unless its author agrees in writing on the issue or pull request, and it is credited there.
- Do not post contest meeting links or other registrant-only material here.

## Safety

High voltage kills, and 110,000 volts in vacuum can also make X-rays. Nothing here is a tested procedure. Do not work above 50 volts unless someone who knows high voltage is with you. Our own bench plan stops at 5,000 volts, in a closed box with a lid switch, with a second person present and nobody holding the wand while it is live. The full 110,000 volts belongs in a laboratory set up for it.
