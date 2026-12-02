# Day 1: Live Source Check

Business Automation with AI Advent · Tool: TinyFish

Fact-check a claim against live sources before you post it.

## Who this is for

Any business owner who posts numbers, prices, dates, or stats in public:
social posts, ads, a website, a flyer. If it has a figure in it, this
routine checks the figure first.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- The draft text you are about to publish
- 10 minutes

## Steps

1. **Pull out every checkable claim** in your draft: each number, date,
   price, deadline, and named fact. Make a short list.
2. **Fetch the primary source** for each claim with TinyFetch. Go to the
   original page the claim came from, not a post quoting it.
3. **Corroborate with TinySearch.** Find at least one independent source
   for the same fact. Two sources that trace back to the same page count
   as one.
4. **Compare and mark each claim:** confirmed, corrected (write down the
   live value), or unverifiable (no live source settles it).
5. **Fix the draft** with the corrected values. Drop or soften any claim
   you could not verify. Never publish a number you only remember.
6. **Save the check** with the draft: source URLs and the date you ran
   it, so anyone can re-run it later.

## Worked example

Our marketing draft for a read-aloud app said 1 in 3 fourth graders
read below the basic level. That figure came from old data.

The live check went to the primary source, NAEP (the national reading
assessment), and corroborated it against current reporting:

- Old draft claim: 1 in 3 (about 33%) below basic
- NAEP 2024, the current report: **40% of fourth graders scored below
  Basic in reading**, up from 37% in 2022
- Only 31% read at proficient or above

The campaign was corrected before it ever ran. The wrong stat would
have understated the very problem the app exists to help with.

## Full package

The complete, tested skill (Live Source Check v2.2.5), with verdict
formats and edge cases, is in this repo:
[live-source-check](../live-source-check/)
