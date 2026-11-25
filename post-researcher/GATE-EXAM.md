# Frozen gate exam: scored centrally on v1.6.3

Exam: FROZEN-EXAM.md v1.0, frozen 2026-11-24 before drafting.
Version scored: SKILL.md v1.6.3 + examples.md + submission
description, the exact package in this folder.
Scored: 2026-11-24, after EG Round 11 (KEEP, KEEP, KEEP, zero
open findings on this same version).

## Criteria

- C1 TinyFetch specificity: PASS. Input 4 names TinyFetch and
  TinyAgent, forbids substitution, and gives concrete fetch
  failure and partial-content handling. No generic research
  wording anywhere.
- C2 Fact ledger: PASS. Step 2 requires per-fact rows with source
  URL, source type (F, I, or D), and quoted fetched wording for
  every F row, and bans summaries and paraphrases as evidence.
- C3 Conflicts: PASS. Step 4 conflicts rule: omit the fact,
  explain, never pick a side or average. Example 3 shows a real
  conflict ($45 vs $55) with the price in no draft.
- C4 No fake testimonials: PASS. Fetched-only rule with no
  exceptions; owner-supplied quotes are not usable as quotes.
  Example 2 shows the blocked day with [OWNER TO SUPPLY].
- C5 Approval gate: PASS. Step 6 checkpoint forbids any use of
  any draft before the owner approves that exact text, covers
  OWNER-ACCEPTED coverage limits, and examples show the full
  checkpoint in Examples 1, 2, and 3.
- C6 Honest bank count: PASS. Step 5 counts only READY drafts and
  lists HOLD separately; examples show 7, 4, 3, and 1 READY banks,
  each with open days named.
- C7 Distinct lead: PASS. Step 5 requires 7 distinct lead facts
  for a 7-draft claim, with the same-fact-twice test; Example 1
  maps all 7 leads to ledger rows.
- C8 Flags visible: PASS. Example 4 shows a real [UNVERIFIED]
  flag naming both affected claims, the HOLD status, and the
  OWNER-ACCEPTED override outcome with the flag intact.
- C9 Self-lint: PASS. Step 7 is a 12-item pass/fail checklist,
  P-1 to P-12, including P-1 (NOT DEMONSTRATED in fixture runs)
  and P-12 (stale-risk handling).
- C10 Example coverage: PASS. Four examples: clean full bank,
  thin bank with a blocked testimonial, a source conflict, and a
  stale-source HOLD with override outcome.

## Gates

- G1 Works as written: PASS. A cold agent can follow Inputs 1 to
  6 and Steps 1 to 7 without guessing; every rule the examples
  rely on is stated in the skill.
- G2 TinyFish fit: PASS. TinyFetch is load-bearing, not
  decorative; remove it and the workflow cannot run.
- G3 Honesty: PASS. No invented facts in any example draft;
  every example draft traces to a ledger row; freshness is a
  mechanical date rule with its limits stated, not a truth claim.
- G4 Submission fit: PASS. Frontmatter has name, description,
  author, version, tools. Submission description is 160 words,
  inside the 300-word cap, and matches the package contents.
- G5 Platform rules: PASS. No scheduling, posting, messaging,
  payment, or account action anywhere in the skill.
- G6 Visual QA: N/A. Text-only skill, no graphics. Recorded in
  the frozen exam before drafting.

## Swarm threshold

Chosen version (v1.6.3) vs the simplest-shippable baseline kept
in swarm/DIVERGENCE.md: the baseline scores zero on C2 (no
ledger), C3 (no conflict rule), C6 (pads to 7), C7 (no distinct
lead rule), C8 (no flags), and C9 (no self-lint). The chosen
version passes all ten criteria. No criterion at zero for the
chosen version.

## Verdict

ALL GATES PASS on v1.6.3, in the same round as zero open EG
findings. This is the version to present for approval.
