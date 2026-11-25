# Stale Sign Check - TinyFish Agentic App Bounty Package
This is a research-only consistency check. It never contacts a business and contains no outreach drafts; contact details are stripped by the guardrail before anything is written down.
Tier: Agentic App, $50 gift card + 50 leaderboard points if approved (approval-based, not winner-take-all)
Exam: EXAM.md, TF-LLS-EXAM-2026-11-24-v1, frozen 2026-11-24
Status: Design package plus a runnable build and a live snapshot brief (both added 2026-11-25, see LIVE-RUN.md). NOT submitted. Nothing signed up, nothing contacted. Blockers B2 and B3 below remain; B1 is cleared.

## What is in this package
- EXAM.md: the frozen judging exam and gates this entry was scored against, with unverified items flagged, not hidden
- SPEC.md: the full app spec, v32, the version scored in the final gate exam (see rounds/ROUND-LOG.md for every round: 32 Elephant Goldfish rounds, EG32 closing KEEP x3 with zero open MODIFY or KILL)
- demo-script.md: a timed, honest demo set in Ada, OK, plus the reviewer reproduction path
- example-brief.md: a complete worked brief on clearly labelled synthetic sample data, showing format, evidence layout, scoring, appendices, the fetch log format, the guardrail test result, and worked extraction examples
- submission-text.md: the exact judge-facing submission text for this version
- rounds/ROUND-LOG.md: swarm, Elephant Goldfish verdicts per round, gate scores, and dispositions
- swarm/: the 8-family swarm source material
- build/stale_sign_check.py: the runnable build (Steps 1 to 5, TinySearch and TinyFetch), added 2026-11-25
- LIVE-RUN.md: the first live run record, 2026-11-25, including the pilot numbers SPEC Section 9 requires and the build corrections the live runs forced
- live-brief-2026-11-25.md: the live snapshot brief from that run (real Ada, OK businesses, real fetched sources, guardrail-clean)
- SPEC-v1.md: the superseded v1 draft, kept for the round record. Do not submit v1.

## One-sentence pitch
Stale Sign Check checks whether a business's own public sources contradict each other, for a reviewer with a recorded, consistency-checked basis to check them (own business, association members, or existing clients), and shows each contradiction with dated source evidence a human verifies.

## History line (internal, not judge-facing)
This entry began as TinyFish Idea 1, Local Lead Scout. Elephant Goldfish round 1 found that the lead framing was the core failure, not a wording problem, so v2 restructured the input model, the name, the score, and the outputs, and v3 removed town mode, ranking, and export, and made the basis check roster- and reference-based. The judge-facing product in v2 and v3 is not a lead tool.

## Submission steps (for Rusty, after his approval of this exact version only)
1. Rusty logs in to TinyFish (tinybounties.com and the TinyFish join step). DONE 2026-11-25: Rusty is registered and logged in, and the live runs in LIVE-RUN.md were made through his account's API access.
2. Rusty confirms the current monthly Bounty Board Agentic App slot, its exact deadline, and its submission form fields, all of which are login-gated and UNVERIFIED in EXAM.md (U1, U2). If the slot or its rules differ from EXAM.md, the exam must be re-frozen and this version re-scored before submitting.
3. Done 2026-11-25: the live snapshot brief exists (live-brief-2026-11-25.md) and its guardrail pass is recorded in LIVE-RUN.md. Also done 2026-11-25: submission-text.md was revised so its Honest status paragraph states the first live run's headline plainly (all 5 businesses Appendix A on lineage, score did not fire). Rusty's approval of that revised text is still required before submitting.
4. Paste the approved submission text, attach SPEC.md, demo-script.md, and the live snapshot brief.
5. Submit only the version Rusty approved. Approval of this version does not approve any later edit.

## Submission blockers (must be cleared after approval, before submitting)
B1. CLEARED 2026-11-25. The runnable build exists (build/stale_sign_check.py) and the live snapshot brief exists (live-brief-2026-11-25.md), from real runs through the TinyFish API. The synthetic example brief remains in the package, labelled synthetic, for format verification only. See LIVE-RUN.md for what the live run actually found, including the all-Appendix-A outcome.
B2. Current drop deadline and form fields are unverified in this package's EXAM (U1, U2). The verified Rulebook exam in the goal workspace (TF-EXAM-2026-11-25-v2) records the next drop as opening Dec 1, 2026 and closing Dec 9, 2026 11:59 PM PT (weekday labels corrected 2026-11-25: Dec 1 is a Tuesday, Dec 9 a Wednesday); form fields still need a live check at claim time.
B3. Post-login verification from the earlier TinyFish entry (EXAM U4): CLEARED 2026-11-25. The login happened, the verified Rulebook was read from the live dashboard, and this package's build ran live through the account's API (LIVE-RUN.md).
None of these blockers is hidden in the judge-facing text: submission-text.md states B1 plainly.

## Costs
Luna / OpenAI delegate calls in this ideation run: none. Cost logged: $0.00, nothing to add to the ai-cost-tracker for this entry. Swarm and Goldfish passes were Muse subagents in isolated briefs.

## Rules this package was built under
No em-dashes anywhere in the package. No invented business data presented as fact. No unverifiable capability, accuracy, or time-saving claims. No signup, submission, or contact of any kind without Rusty's approval of the exact final version.
