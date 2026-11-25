---
name: live-source-check
title: Live Source Check
description: Verify prices, dates, statuses, and claims against the live web using TinyFetch and TinySearch, then deliver the verdict as a glance-first digest with evidence. TinyFish does the checking; nothing is taken on trust.
category: Research
version: 2.2.5
author: Rusty Jordan
license: MIT
---

# Live Source Check

Do not trust the document. Check the live page.

Use this skill when someone needs a fact verified against the web as
it is right now: a price quoted in a doc, a deadline on an event page,
a status someone reported second-hand, a claim in an article. The
skill drives TinyFish (TinyFetch and TinySearch) to fetch and search
the live web, compares what comes back against what was expected, and
delivers a verdict with evidence, formatted so the reader gets the
answer at a glance.

This skill cannot run without TinyFish. If TinyFetch and TinySearch
are unavailable, STOP and report that. Never simulate a fetch, never
fill in a value from memory, and never present a remembered or
invented value as a live result. A check that did not happen is
reported as not run, not as confirmed.

## How TinyFish is used (the engine, not decoration)

| Endpoint | Role in this skill | Points |
|---|---|---|
| TinyFetch | Fetches each live target URL and returns its current content: the price, date, status, or statement being checked | 50 |
| TinySearch | Finds independent corroborating sources for the same item (the same product at another retailer, the official page behind a second-hand claim) so verdicts rest on two sources wherever corroboration exists, and are labelled single-source when it does not | 50 |

Combined endpoint use: 100 points. Optional escalation: when a target
page cannot be read by TinyFetch (heavy script rendering, interaction
required), note the failure and escalate that one target to TinyAgent
or TinyBrowser if available; if they are not available, the item is
UNREACHABLE (see verdicts), never guessed.

The output is impossible without these calls: every verdict line in
the digest cites content that a TinyFetch or TinySearch call returned
in this run, with the source URL and the fetch time.

## Inputs (intake, step 0)

Collect before running:

- **Targets:** one or more live URLs to check, OR a claim/topic with
  no URL (then TinySearch finds the sources first, step 2 runs before
  step 1 for that item).
- **Check items:** for each target, the specific field to verify and
  the expected value if one exists ("price, expected $249";
  "registration deadline, expected Dec 5"; "status, expected open").
  No expected value is fine: the skill then reports the live value
  and corroboration only.
- **Mode:** one-shot, or repeat (the user wants this checked again
  later; see step 5).

If the field to verify is not identifiable, ask. Do not check "the
page" in general; a check without a field produces no verdict.

## The workflow (end to end)

1. **Fetch the targets.** For each URL, call TinyFetch on the live
   URL. Record: URL, fetch timestamp, and the exact value found for
   the check field (quote the relevant snippet). If the field is not
   on the returned page, mark the item NOT FOUND ON PAGE; do not
   infer it from other text.
2. **Corroborate.** For each item, call TinySearch with a query built
   from the item's identity plus the field (product name + "price",
   event name + "registration deadline", claim's key phrase). Take
   the top independent result (different domain from the target where
   possible) and TinyFetch it; record its value for the same field.
   Different domain is not enough on its own: if the result merely
   republishes the target's own content (same wire copy, or a "via"
   attribution back to the target's domain), it is the SAME source,
   not corroboration — discard it and take the next search result.
   If search returns nothing genuinely independent, record NO
   CORROBORATION and let the verdict say so. If the only page that
   states the field is another page from the same publisher as the
   target (not a republication, but not independent either), use it
   and label it "same-publisher corroboration" in the digest:
   agreement is agreement, but the digest must not call it
   independent.
3. **Compare.** For each item, compare three values where available:
   expected (from intake), live target value (step 1), corroborating
   value (step 2). Assign exactly one verdict per item:
   - **CONFIRMED** — live value matches expected, and corroboration
     agrees (or no expected value and both live sources agree).
   - **CHANGED** — live target value differs from expected, and
     corroboration supports the new live value.
   - **CONFLICT** — live sources disagree with each other, or the
     target contradicts the claim being checked. The digest shows
     both values; the skill never picks a winner silently.
   - **UNREACHABLE** — the target could not be fetched (error, block,
     or escalation unavailable). No value is reported for it.
   - **NOT FOUND ON PAGE** — fetched fine, the field is absent.
   **Single-source rule:** when an item has NO CORROBORATION, assign
   its verdict from the target fetch alone (CONFIRMED, CHANGED,
   UNREACHABLE, or NOT FOUND ON PAGE; CONFLICT is impossible with one
   source) and append "(single-source)" to the verdict everywhere it
   appears, including the subheader if that item is the headline.
   A single-source CHANGED is reported as observed but
   uncorroborated, never with the same confidence as a two-source
   CHANGED.
   **Unreachable target, corroboration found:** if the target is
   UNREACHABLE but the corroborating fetch returned a value, the
   verdict stays UNREACHABLE. Report the corroborating value in
   Details, labelled as not checked against the target, so the
   reader sees what the second source says without the digest
   pretending the target was ever read.
4. **Repeat runs only — diff against the last check.** If a previous
   digest for the same target + field exists in the conversation or
   the user's notes, compare the new live value to the last recorded
   live value and add a "since last check" note when it moved. The
   previous value must come from that recorded digest, never from
   memory of the page.
5. **Apply the interruption gate.** Decide whether this digest
   interrupts anyone:
   - **Send now** — any item is CHANGED or CONFLICT, or the user
     asked for this check's result.
   - **Batch** — everything CONFIRMED and the user did not ask to be
     told. Hold it in the check log. Batched digests are delivered as
     one-line entries appended to the next digest that IS sent, or at
     the digest cadence named at intake (default: a weekly summary),
     whichever comes first. The full evidence Details stay attached
     to the held digest in the log, so nothing batched is ever lost,
     only deferred.
   - **Suppress** — nothing could be checked (all UNREACHABLE) and
     the user did not ask. Log the failed run; do not send an empty
     alert. (If the user DID ask, an all-UNREACHABLE result is sent:
     "could not check" is itself the answer.)
6. **Deliver the digest** in the glance format below. One digest per
   check run; one topic (check set) per digest.

## Output format (the glance layer)

The design target is a verdict the reader grasps in about three
seconds (a target, not a measured claim); the evidence is one layer
down.

1. **Header** — one line: what was checked and the headline verdict.
   Must make sense alone. Good: "Price check: 1 of 3 changed".
   Bad: "Check complete".
2. **Subheader** — only the decision-relevant fact: which item moved
   and to what. "Widget Pro now $229 (was $249)".
3. **Details** — the evidence, one block per item: verdict, live
   value, expected value, corroborating value, source URLs, fetch
   timestamps, and the quoted snippet the value came from. Every
   value in Details traces to a TinyFetch/TinySearch return from
   this run. Nothing else goes in Details: no background the check
   did not produce.

Plain-text surfaces use the same three parts: header line, subheader
line, then a "Details:" block. Card surfaces put Details behind a
single collapsed control; never clip it.

## Self-lint (run before delivering — PASS or REVISE)

- [ ] **C-1 Live calls made:** TinyFetch ran on every target and
      TinySearch ran on every item in this run; the call log exists
- [ ] **C-2 Evidence attached:** every verdict cites a source URL and
      fetch timestamp from this run
- [ ] **C-3 No invented values:** every number/date/status in the
      digest was returned by a call in this run or supplied at
      intake as the expected value (and labelled expected)
- [ ] **C-4 One verdict per item:** each item has exactly one of
      CONFIRMED / CHANGED / CONFLICT / UNREACHABLE / NOT FOUND, with
      "(single-source)" appended whenever corroboration was absent,
      and no corroboration counted from a page that merely
      republishes the target's own content
- [ ] **C-5 Conflicts shown, not settled:** any CONFLICT shows both
      values and both sources
- [ ] **C-6 Gate applied:** send / batch / suppress decision stated,
      with the reason
- [ ] **C-7 Standalone header:** header + subheader make sense with
      the thread hidden
- [ ] **C-8 Failures honest:** unreachable or missing fields are
      reported as such, never smoothed over

## Reviewer quick-run (run the whole skill in under 15 minutes)

A reviewer with TinyFish access can execute the full workflow once,
end to end, against this stated live target (substitute any product
or event page to re-run it):

- **Target:** https://tinyfish.ai/blog/tinyfish-student-program
  (the TinyFish Student Program announcement)
- **Field:** when new bounties drop on the Bounty Board
- **Expected (true at packaging, 2026-11-25):** at the start of
  each month

Steps: (1) TinyFetch the target and record the drop cadence it
states, with the timestamp. (2) TinySearch "TinyFish bounty
program" and TinyFetch the top result that states the cadence (a
TinyFish programs page or announcement) for the same field.
(3) Compare: if both live sources agree with expected, the verdict
is CONFIRMED and the gate batches the digest (nothing moved). If a
source now states a different cadence, the verdict is CHANGED and
the gate sends it. Either outcome is a complete run: intake, two
live calls, comparison, verdict, gate, digest. No step requires
data that is not fetched live in the run.

Why the Bounty Board itself is not the quick-run target: the board
at tinybounties.com is login-gated. TinyFetch returns only its
public landing page, which carries no drop status, so a check
against it honestly ends at NOT FOUND ON PAGE (verified in a live
run, 2026-11-25). That is a correct outcome for a real check; it
just cannot demonstrate the full workflow, which is the quick-run's
job.

## When NOT to use this skill

- The answer does not depend on the live web (math, the user's own
  files, a decision). Checking would be theatre.
- The user wants a purchase made or a form submitted. This skill
  verifies; it does not transact.
- The target is behind a login the agent has no access to. Report
  that instead of checking a public summary page and calling it the
  same thing.

## Worked examples

All fetched values in these examples are illustrative samples written
for this package, labelled as such; in a real run every value comes
from that run's TinyFetch/TinySearch returns and carries its real
timestamp. The flow, verdicts, and format are exactly what the skill
produces.

### Example 1 — Price check, one changed

**Intake:** Check the price on a product page (URL supplied).
Expected: $249. Mode: one-shot.

**Calls (illustrative returns):**
> TinyFetch(target URL) -> page lists the product at $229
> TinySearch("product name + price") -> a second retailer's listing
> TinyFetch(that listing) -> also $229

**Verdict:** CHANGED (live $229, corroborated; expected $249 stale).

**Digest delivered (gate: SEND NOW, a price moved):**

> **Header:** Price check — 1 item, price moved
> **Subheader:** Now $229, expected $249 · corroborated at 2 sources
> **Details:** Item: product page (URL) · Verdict: CHANGED ·
> Live: $229 · Expected: $249 · Corroboration: second retailer,
> $229 · Fetched: [timestamp of the run] · Snippet: the price line
> as returned by TinyFetch.

**What a generic "check this page" prompt misses:** it would report
the first number it saw. This skill's verdict rests on the fetched
target PLUS an independent corroborating fetch, and the digest shows
both, so the reader can trust the change is real and not a page glitch.

### Example 2 — Repeat deadline check, date moved since last run

**Intake:** Re-check an event registration page checked last week.
Field: registration deadline. Last recorded live value (from last
week's digest): Dec 5.

**Calls (illustrative returns):**
> TinyFetch(event URL) -> "Registration closes Dec 8"
> TinySearch(event name + "registration deadline") -> the organizer's
> news post announcing the extension to Dec 8

**Verdict:** CHANGED, with a since-last-check note (Dec 5 -> Dec 8).

**Digest delivered (gate: SEND NOW, a deadline the user is planning
around moved):**

> **Header:** Deadline check — registration moved to Dec 8
> **Subheader:** Was Dec 5 at last check · organizer confirms extension
> **Details:** Verdict: CHANGED · Live: Dec 8 · Last check: Dec 5 ·
> Corroboration: organizer's news post, Dec 8 · Sources: event page
> + news post URLs · Fetched: [timestamp of the run].

**What changed vs a one-off check:** the verdict compares against the
previous recorded digest, not against what anyone remembers the page
saying, so "moved" is evidence, not impression.

### Example 3 — Claim check, sources conflict

**Intake:** A forwarded message claims a conference "has moved to
March." No URL. Field: conference dates.

**Calls (illustrative returns):**
> TinySearch(claim's key phrase) -> the conference's official site
> TinyFetch(official site) -> dates listed as February, unchanged
> TinyFetch(a community post repeating the claim) -> says March, no
> source cited

**Verdict:** CONFLICT. The official page says February; the March
claim traces to an unsourced post.

**Digest delivered (gate: SEND NOW, a conflict the user was about to
act on):**

> **Header:** Claim check — "moved to March" not confirmed
> **Subheader:** Official site still lists February · claim is unsourced
> **Details:** Verdict: CONFLICT · Official source: February dates
> (URL, fetched [timestamp]) · Claim source: community post, March,
> no citation (URL) · The skill does not settle this; the official
> page is shown first because it is the primary source, and the
> conflict itself is the finding.

**What the skill refuses to do:** declare the claim false. It shows
which source says what, with provenance, and lets the human decide.

### Example 4 — All confirmed, gate batches it

**Intake:** Weekly re-check of three pages (a price, a deadline, a
status). All previously recorded values supplied.

**Calls (illustrative returns):** TinyFetch on all three targets;
TinySearch corroboration on each. Every live value matches its
expected/recorded value; corroboration agrees.

**Verdicts:** CONFIRMED x3.

**Digest (gate: BATCH — nothing moved and the user did not ask to be
interrupted):** nothing is sent now. The digest is held for the next
scheduled summary, where it appears as one line: "Weekly check: 3 of
3 confirmed, no changes." The full evidence Details are kept with the
held digest, so a later question can still be answered from the
recorded fetches.

**Why this matters:** a checker that interrupts on "all fine" trains
the user to ignore it, including the day something actually changes.
The gate is part of the verification, not an afterthought.

## If this skill is claimed as a TinyFish bounty

The claim needs all of these (full checklist in claim-checklist.md
in this package):

1. A link to the working build: this SKILL.md, staged in the
   author's GitHub repository (the exact link is supplied with
   the claim). The repository is private outside the claim
   window by the author's choice; before any claim is filed it
   is made reviewer-accessible for the whole review period, and
   no claim is filed until the link opens for a reviewer.
2. Notes on what it does and HOW TinyFish is used: TinyFetch fetches
   the target and the corroboration page, TinySearch finds the
   corroboration page. That is the endpoint use the points are paid
   on (TinyFetch 50, TinySearch 50).
3. A LinkedIn post tagging TinyFish, with its link in the claim.
4. A share of the build in the TinyFish Discord #showcase channel.
5. Timing: the Rulebook's general cadence is that drops land the
   first Monday of the month and close the following Tuesday at
   11:59 PM PT, with claims opening Tuesday and reviewed within
   5 working days. This drop is an exception to that weekday
   pattern: the Dec 2026 drop is recorded (from the Rulebook/
   dashboard, 2026-11-25) as opening Dec 1 and closing Dec 9,
   2026 at 11:59 PM PT, and Dec 1, 2026 is a Tuesday and Dec 9
   a Wednesday. Treat the recorded dates as this drop's schedule
   and re-verify them, and the exact claims-open day, on the
   live board when the drop opens, because drops can change
   terms.

## Origin

The verification workflow in this skill (fetch, corroborate, compare,
verdict, gate) was written for this package. The glance output format
(header / subheader / Details) is the author's own earlier work,
reused here as the delivery layer. The worked examples are
illustrative reconstructions, not transcripts of real runs, and no
measured results are claimed anywhere in this package.
