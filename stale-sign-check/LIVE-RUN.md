# Stale Sign Check - First Live Run Record
Date: 2026-11-25 (America/Chicago). Build: build/stale_sign_check.py
(TinySearch and TinyFetch through the TinyFish API). Four full runs
were made the same day while the build was corrected; this record
reports the final run, with the corrections listed below.

## The run

- Supplied list (operator-supplied member list, Ada, OK): Amber's
  Sweet Shoppe, Perfect Blend Coffee House, Shaw's Barber Shop,
  JB's Ace Home Center, Dahlia Floral Design.
- Searches: 15 (3 per business, the Section 5 templates).
- Fetch attempts: 23, inside the Section 5 budget (max 7 per
  business). Fetched successfully: 12. Failed: 7 login-walled
  (every Facebook page), 2 bot-blocked (two Square/owner sites),
  2 invalid_url (one business's own site, both URL forms).
- Elapsed time, final run: 37.5 seconds for 5 businesses. The four
  runs ranged from 37 to 86 seconds.
- Guardrail pass: 0 emails, 0 phone numbers in the brief or logs.
- Repeatability (Section 7): extraction and scoring re-run 3 times
  per business over the held fetched set, identical every time.

## Results (final run)

- Businesses reaching Medium confidence or above: 0 of 5.
- All 5 businesses: Appendix A, score 0, for the reason SPEC
  Section 9 predicts: no fetched directory page credits an upstream
  feed, so no positive lineage reason could be recorded, the safe
  default fired, and no business reached 2 provenance families.
  This was verified by hand on the fetched pages, not assumed:
  Yahoo Local and loc8nearme listing pages state no data source
  for their listing data.
- Extraction accuracy, spot-checked against the fetched text:
  directory hours parsed exactly (for example JB's Ace Home
  Center on Yahoo Local: Mon to Fri 7:30 AM to 6:00 PM, Sat
  8:00 AM to 3:00 PM, matching the page line for line).
- A real published disagreement exists in the fetched set and is
  recorded here because the brief, correctly under the rules,
  cannot score it: JB's Ace Home Center's Saturday close is
  3:00 PM on Yahoo Local and 1:00 PM on loc8nearme.
- One business's own website (Perfect Blend Coffee House) could
  not be fetched in either URL form (invalid_url twice). One
  located "website" (Shaw's Barber Shop) was a directory profile
  page and was recorded as Ownership Unverified, not Family O.

## Build corrections made during the live runs

1. Score lines were duplicated by the repeatability re-runs
   (notes were appended on every scoring pass). Fixed: scoring is
   now side-effect free, notes merge once.
2. Hours present but unparseable (Cannot Verify) were scored as
   hours missing. Fixed: completeness item 1 now requires hours
   to be absent from every usable source, per Section 7.
3. A Facebook group post was accepted as a business's social
   page. Fixed: only page-form URLs are accepted as the social
   source.
4. A directory profile page was accepted as the business's own
   website. Fixed: owner-site verification now refuses pages that
   present the business as a listing record (its website shown as
   a data field, a category, claim prompts).
5. A business name carried only in the page title was treated as
   not shown. Fixed: the name check reads the title as well as
   the body text.
6. An invalid_url homepage gets one corrected-URL attempt (www.
   prefix toggled) as part of locating, recorded in the fetch log.

## Exam notes and known gaps (recorded 2026-11-25)

- The frozen exam for this entry (TF-LLS-EXAM-2026-11-24-v1)
  predates the v3 restructure recorded in the round log, which
  removed ranking, scoring-as-ordering, and town-and-category
  discovery BY DESIGN (they were the v1 defects the Elephant
  Goldfish rounds killed). The build follows SPEC v32: scores are
  out of 75, input is a supplied member list, and there is no
  need-ranking. Lines of the old exam that require the removed
  features cannot pass and are not defects in this build.
- SPEC Section 5 maps the multi-step loop to TinyAgent as the
  executing agent. In this build the loop runs in the local runner
  (build/stale_sign_check.py) calling TinySearch and TinyFetch
  directly; the TinyAgent API endpoint itself was not called. The
  verified TinyFish Rulebook criterion (TinyFish does real work on
  the live web) is met by the Search and Fetch calls; whether a
  judge additionally wants the Agent endpoint used is a submission
  decision for Rusty, recorded here rather than hidden.
- The live brief now ends with a Reviewer next steps checklist
  (added after the live runs, re-rendered from the run's held
  results; no new fetches).

## What this means for the entry

Blocker B1 is cleared: a runnable build and a live snapshot brief
(live-brief-2026-11-25.md) now exist. The honest headline from the
first live run is the one Section 9 forecast: on a real small-town
list, the lineage rule keeps most businesses in Appendix A, and
the product's delivered value is the dated, sourced record of
what could not be verified and why, plus the exceptions it does
catch (an unfetchable owner site, a directory-only presence).
The discrepancy score did not fire on this list. Any submission
text must say that, and submission-text.md will need a revision
pass before Rusty approves a version for the Dec 1 drop.
