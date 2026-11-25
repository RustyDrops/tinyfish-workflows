# TinyFish Skill Bounty Package — Live Source Check

**Status: PREPARED ONLY — not submitted, not claimed.**
Nothing in this folder has been sent anywhere. Submission happens
only in the Dec 1 drop window and only with Rusty's approval of this
exact package.

## What this is

A submission package for the TinyFish Bounty Board, Skill tier
($20 gift card if approved). The skill, **Live Source Check**, verifies
prices, dates, statuses, and claims against the live web: TinyFetch
fetches each target page, TinySearch finds an independent
corroborating source, the skill compares expected / live /
corroborating values, assigns a verdict per item, and delivers a
glance-first evidence digest. TinyFish does the checking; the glance
format is only the delivery layer.

## Why this package was reworked (2026-11-25)

The previous package (At-a-Glance Updates, v1.3.2) was a formatting
skill: TinyFish did no work in it. The verified Rulebook (read live
2026-11-25 after login) requires approval criterion (a): TinyFish
must search, read, or act on the live web, not canned data, and (b)
the build must work end to end. A formatting-only skill fails both.
The package was therefore pivoted: the glance method survives as the
output layer, and a TinyFetch + TinySearch verification workflow is
now the engine. Scored against frozen exam TF-EXAM-2026-11-25-v2.

## Verified Rulebook facts this package is built against

- Skill tier: $20 gift card if approved.
- Submission: link to the working build + notes on what it does and
  HOW TinyFish is used.
- Skills also require a LinkedIn post tagging TinyFish (link included
  in the claim) and a share in the Discord #showcase channel.
- Approval criteria (all must pass): (a) TinyFish does real work on
  the live web, not canned data; (b) works end to end, not just a
  demo; (c) original work, checked for copying.
- Points per endpoint: TinySearch 50, TinyFetch 50, TinyAgent 100,
  TinyBrowser 50; combos more. This skill uses TinyFetch + TinySearch
  = 100 points.
- Drops: first Monday of each month, closing the following Tuesday
  11:59 PM PT. Board currently EMPTY (Drop 002 closed Nov 17).
  Next drop recorded as opening Dec 1, 2026 and closing Dec 9,
  2026 11:59 PM PT (weekday erratum corrected 2026-11-25: Dec 1
  is a Tuesday and Dec 9 a Wednesday, so this drop's recorded
  dates do not match the usual weekday pattern; re-verify on the
  live board Dec 1). Claims open Tuesday, reviewed within
  5 working days.

## Package contents

| File | Purpose |
|---|---|
| `SKILL.md` | The whole skill, v2.2.5, single self-contained file: intake, TinyFetch/TinySearch workflow, verdict taxonomy, repeat-run diffing, interruption gate with a defined batch-delivery path, glance output format, PASS/REVISE self-lint, reviewer quick-run against a stated live target, 4 worked examples with illustrative labelled returns, plus the bounty claim section. Confirmation Goldfish round on v2.2.2 (2026-11-25): KEEP x3, H1-H5 and R1-R7 PASS in all passes; v2.2.5 changes ONLY the claim section's Dec 2026 drop-date wording (weekday erratum) and is re-confirmed by a fresh round before staging; live quick-run evidence in goal hidden_files/live-tests/lsc-final-2026-11-25/ |
| `submission-description.md` | Claim notes text: what it does and HOW TinyFish is used (word count re-verified at packaging) |
| `claim-checklist.md` | Dec 1 drop claim-readiness checklist: Rusty's actions, Ann's prep, timing |
| `claim-drafts.md` | The actual LinkedIn post and Discord #showcase texts, drafted and ready for Rusty's review and posting in the claim window |

## Claim artifacts: what exists now vs in the window

The claim itself can only be filed inside the Dec 1 - Dec 9 drop
window, and the LinkedIn post and Discord share are claim-window
actions (they announce the claimed build). What exists NOW is
everything that can exist before the window: the build (SKILL.md),
the claim notes, and the finished social drafts in claim-drafts.md.
Staging, done early with Rusty's approval (2026-11-25): the
working-build link is staged in the PRIVATE repo
RustyDrops/tinyfish-bounty-skills, path
`live-source-check/SKILL.md`, verified resolving on an
authenticated view. The repo stays private until the
competitions end, per Rusty's decision. What is created in the
window, in order: (1) the repo is flipped public for the claim/
review window OR an alternative reviewer-accessible link is
supplied (Rusty's decision at claim time; reviewers must be
able to open the link during Dec 2-9); (2) Rusty posts the
LinkedIn draft and the Discord share; (3) the claim is filed
with the build link, the notes, and the LinkedIn post link.

## What "working build" means for the Skill tier

For a Skill submission, the working build IS the SKILL.md: a
self-contained skill file that any agent with TinyFish tool access
(TinyFetch / TinySearch) runs as-is. It needs no server, install, or
account of its own. The "Reviewer quick-run" section of SKILL.md is
its run procedure, executable in under 15 minutes against a stated
live target. The staged link is the claimable URL of that file,
made reviewer-accessible for the claim window.

## Open items (not package defects)

- Rusty's TinyFish profile still lacks shipping address, Discord
  handle, and LinkedIn (skipped at setup). The Discord handle and
  LinkedIn are needed for the claim's social steps; see
  claim-checklist.md.
- Working-build link: STAGED 2026-11-25 in the private repo
  RustyDrops/tinyfish-bounty-skills (live-source-check/SKILL.md).
  Remaining decision is Rusty's at claim time: flip the repo
  public for the Dec 2-9 claim/review window or supply an
  alternative reviewer-accessible link. The claim is not filed
  until the link opens for a reviewer.
