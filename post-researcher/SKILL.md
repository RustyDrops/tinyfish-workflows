---
name: post-researcher-7-day-content-bank
title: Post Researcher: 7-Day Content Bank
description: Turn 3 to 5 source links into a week of researched, source-cited social drafts using TinyFetch first. No invented facts, no fake testimonials, nothing published without owner approval of the exact text.
category: Content
version: 1.6.3
author: Rusty Jordan
license: MIT
---

# Post Researcher: 7-Day Content Bank

Turn 3 to 5 links the owner trusts into a review-ready bank of social
drafts for the next 7 days. Every factual claim in every draft traces
to a page TinyFetch actually fetched (an F row), or to a derivation
shown from a fetched fact plus a schedule input (a D row). Owner
inputs (I rows) cover only non-factual workflow items: the week
dates, the voice note, the platform, approval decisions. An owner
input is never evidence for a factual claim about the business.
Anything that cannot be traced to an F or D row is flagged or
dropped. Nothing is published, scheduled, or sent.

This is the content skill that refuses to invent. Its value is not
that it writes faster. Its value is that an owner can check every
draft against its sources in minutes, because the skill shows its
work in a fact ledger and stops at an approval checkpoint.

## When to use this skill

- The owner has 3 to 5 source links: their own pages, a product page,
  an article, an event page, a menu, a schedule, a FAQ.
- They want a week of drafts in their voice, ready to review.
- Accuracy matters more than volume: dates, prices, names, and claims
  must be right or visibly flagged.

Do not use it to invent a content calendar from a topic alone. With
no source links, there is no bank. Ask for links first.

## Inputs (ask for anything missing, never guess it)

1. Source links: 3 to 5 URLs the owner trusts.
2. Voice note: 3 to 5 tone words, any banned words, and one example
   post in the owner's voice if they have one. If they have none, say
   so in the output and use a neutral, plain voice.
3. Platform and length limit for the drafts (for example, short posts
   for a feed, or longer posts for a Page). If unstated, draft short
   posts under 280 characters and note the assumption.
4. The 7 days the bank covers (dates or weekday names).
5. Page dates, read during Step 1. Freshness in this skill is an
   evidence question, not a trust question, so it is settled by
   fetched evidence only:
   - A time-sensitive fact (price, hours, date, deadline,
     availability) is STALE RISK when its page shows no date, or a
     date before the week the bank covers. Record the page date
     (or "no date shown") in that fact's ledger Notes.
   - A stale-risk flag clears in exactly one way: a fetched source
     that states the fact and shows a date within or after the
     bank week. That can be the original page if it is dated, an
     updated page, or a new link the owner supplies. Fetch it,
     record it as a new F row, and the flag clears.
   - What counts as a page date: a date visible in the fetched
     content itself, such as an updated date, a schedule date, or
     an effective-from date on that page. If the fetched content
     shows no date, the page has no date for this rule, whatever
     its metadata might say elsewhere. A page date is evidence of
     when the page was dated or updated. It is not proof that each
     fact on the page was rechecked that day, and the skill never
     claims it is. The date rule is a stated evidence standard:
     dated and current enough to use, or flagged. Not a truth
     guarantee.
   - No statement clears a flag. If the owner says "the pages are
     current", record it as an I row (an owner input) and nothing
     more. It changes no status.
   - The owner's one power over a flag is an explicit override,
     covered in Step 4: they may accept a flagged fact in writing,
     which makes the draft OWNER-ACCEPTED, never READY, with the
     flag permanently visible. That is the owner taking a stated
     risk, not the claim becoming verified.

What "verified" means in this skill, stated plainly: a fact is
verified when it is traced to a fetched page. TinyFetch proves what
a page says. It does not prove the page itself is up to date or
correct in the world. The date rule above is how the skill handles
that gap with evidence, instead of treating a successful fetch, or
an owner's assurance, as proof of truth.

## The workflow (TinyFetch first, at every step)

### Step 1: TinyFetch every source, in full

Use TinyFetch on each supplied URL and work only from the fetched
content. Search results and snippets are never a source. If TinySearch
is used to find a page the owner named but did not link, TinyFetch
that page before using anything from it.

If TinyFetch fails on a link, returns partial content, or returns a
login or paywall page instead of the real page:
- Record it in the ledger as FETCH FAILED or PARTIAL, with the reason
  shown by the fetch.
- Use nothing from that source.
- Tell the owner which source is missing before drafting, because a
  missing source usually means a smaller bank.

### Step 2: Build the fact ledger before drafting

Extract only facts the fetched pages state. One ledger row per fact:

| # | Fact (as stated) | Source URL | Notes |
|---|---|---|---|
| F1 | The exact claim, in plain words | The fetched URL | Quote the key words if wording matters |

The ledger has three row kinds, always labeled, never blurred:
- F rows: facts from fetched pages (below).
- I rows: owner inputs, non-factual workflow items only: the
  supplied week and day dates, the voice note, the platform and
  length limit, freshness statements, approval decisions, and
  flag overrides. An I row is recorded with "owner supplied" as
  its source. An I row never supports a factual claim in a draft,
  and never clears a flag by itself (see Step 4 for what an
  override does and does not do).
- D rows: derivations, each showing its working: an I row plus an
  F row producing a usable claim. Example: I-1 says Day 6 of the
  bank is Saturday; F-6 says the market stall runs Saturdays; D-1
  derives "the Saturday draft may say the stall is today". Any
  calendar wording in a draft (today, tomorrow, this week, a day
  name) must cite its D row, or the F and I rows it derives from.

Rules for the ledger:
- A fact is something the page states: a date, a price, a name, a
  time, a feature, a step, a quote already published on that page.
- Opinions in a draft (a hook, a question to readers) are not facts
  and need no ledger row, as long as they assert nothing factual.
- If two fetched pages disagree on the same fact, mark it CONFLICT.
  Use only the part both pages agree on, or drop the fact and note
  the conflict in the output. Never pick the more convenient version.
- If a page is vague ("coming soon", "great value"), the ledger row
  stays vague. Do not sharpen it into a date or a number.
- If a page shows a date, record it in the Notes column. Mark a
  time-sensitive row STALE RISK when its page shows no date or a
  date before the bank week (the one rule from Input 5). Drafts
  using a STALE RISK row carry its UNVERIFIED flag and are marked
  HOLD until the flag clears by fetched evidence or the owner
  overrides it (Step 4).

### Step 3: Plan the bank honestly

Map ledger facts to days. One main fact or angle per draft keeps each
post checkable.

- If the ledger supports 7 distinct drafts, build 7.
- If it supports fewer, build fewer and say so at the top of the
  output: "This bank has 5 drafts. The sources support 5. Two days
  are left open rather than padded."
- Never repeat the same fact in new words to fill a day. Never split
  one thin fact across three posts. Padding is a failure, not a fix.
- What counts as distinct: each draft needs its own LEAD fact, the
  fact the post is mainly about, and no two drafts may share a lead
  fact. A supporting fact (for example opening hours tucked into a
  post whose lead is a product) may appear in at most 2 drafts, and
  never as the lead in more than one. If the ledger has fewer lead
  facts than days, the bank is smaller. That is the rule the
  self-lint checks (P-6 and P-11).

### Step 4: Draft in the owner's voice, facts from the ledger only

For each day, write:
- Day and date (as supplied)
- Draft text (within the stated length limit)
- Source line: the ledger IDs the draft uses, for example [F2, F5]
- Any flag: [UNVERIFIED: reason] on anything in the draft that is
  not fully supported, or "Flags: none"
- Status, one rule with one exception: a draft with any
  UNVERIFIED flag is HOLD. The only exception is a dated,
  explicit, written owner override recorded in the ledger: then
  the draft is OWNER-ACCEPTED, it remains visibly flagged, and it
  may be approved only under that recorded acceptance. A draft
  with no flags is READY. There is no fourth case, and no other
  wording anywhere in this skill overrides this rule. A HOLD
  draft is shown so the owner can resolve the flag. It is not
  approvable, and the approval checkpoint must say so and list
  HOLD days separately.
  The three ways a flag resolves, and only these:
  1. Fetched evidence: a fetched source states the fact and shows
     a date within or after the bank week (Input 5). Record the
     new F row, the flag clears, and the draft may become READY.
     If the owner supplies the missing item as text, that does not
     resolve anything: ask for a link to a page stating it, fetch
     that page, and proceed from the fetch.
  2. Drop the detail: the draft is rewritten without the flagged
     claim. That is a new draft; it may become READY if it is
     clean, and it needs approval as a new text.
  3. Owner override: the owner explicitly accepts the flagged
     fact in writing ("use the 9 to 5 hours as written, I accept
     the risk"). The draft's status becomes OWNER-ACCEPTED. It
     never becomes READY, its flag stays visible on the draft and
     in the ledger permanently, and the acceptance is recorded as
     an I row with its date. An OWNER-ACCEPTED draft may be used
     only under that recorded acceptance. It is not verified, and
     the output must never describe it as verified.
  Only a READY draft, or an OWNER-ACCEPTED draft under its recorded
  acceptance, may be approved. Skipping from HOLD straight to
  approval is a gate failure, even if the owner says "approve all":
  "approve all" approves READY drafts only, and the checkpoint
  must say which days it did not cover.

Voice rules:
- Follow the voice note: tone words in, banned words out.
- A draft may rephrase a ledger fact. It may not add a new fact:
  no new dates, prices, counts, superlatives, or results.
- Implication check (where rewrites quietly invent): scan every
  draft for implied facts, not only stated ones. Words like fresh,
  homemade, local, popular, in stock, while they last, no need to
  order, or ready now each imply a fact. If the ledger does not
  state that fact, delete the word or the line. A claim does not
  become safe because it was only implied.
- Operational availability check (the hardest implication): a
  service existing in the ledger never proves it is available on a
  given day. "Orders are open today", "booking is available
  tomorrow", or "walk in this week" each need a source fact about
  availability on that day, plus a calendar check against the
  supplied dates (a next-day service ordered on a closed day does
  not land on a day the business is shut). Calendar words (today,
  tomorrow, this week) must follow from both the supplied dates
  and a ledger fact. If they do not, drop the claim. A ledger fact
  that ends up unused because no draft can use it honestly is a
  success of this check, not a gap in the bank.
- Testimonials and quotes, one rule, no exceptions: a testimonial,
  review, or customer quote may be drafted only from the exact
  text in a fetched source, cited to that source in the ledger.
  An owner-supplied quote does not qualify, however it is supplied:
  it is an assertion, not a fetch. If the owner wants a quote used,
  they can publish it on a page they control and supply that link,
  and then it is fetched and cited like everything else. Until
  then, use the placeholder [OWNER TO SUPPLY: one real customer
  quote, with permission] and leave that day undrafted. Customer
  counts and outcome claims follow the same rule: exact fetched
  text, or nothing.

### Step 5: Run the Gatekeeper check, then stop for approval

Before presenting the bank, run all three questions. Any "no" blocks
the bank until fixed or flagged:

1. Facts verified? Every factual claim traces to an F row, or to
   a D row derived from an F row plus a schedule input, with
   conflicts, failures, and stale-risk flags handled as above.
   No claim rests on an I row alone.
2. Voice clean? Banned words absent, no invented brand history,
   prices, offers, or testimonials.
3. Format checked? Length limits met, source lines present, flags
   visible, day count honest.

End the output with this checkpoint, word for word in spirit:

> APPROVAL CHECKPOINT: These are drafts only. Nothing has been
> published, scheduled, or sent, and no draft may be used, posted,
> or scheduled by anyone until the owner approves that exact text.
> Reply with the day numbers you approve, edits you want, or
> "approve all" for the READY drafts. "Approve all" does not cover
> HOLD drafts, and covers an OWNER-ACCEPTED draft only where its
> recorded acceptance is shown. Any edit creates a new version
> that needs a fresh approval.

Approval covers the exact texts approved. An edited draft is a new
draft and needs a fresh approval before anyone uses it.

## Output format

```
CONTENT BANK: [owner or brand name, or "Unnamed"]
Days covered: [range] | Drafts: [n] of 7 | Voice: [note or "neutral, no voice note supplied"]
Sources fetched: [n] of [total] | Failed or partial: [list or "none"]
Freshness: [per source: page date shown, or "no date shown, stale-risk flags applied where time-sensitive"]
Conflicts: [list or "none"]

SCHEDULE AND INPUTS (I rows)
[I-1: week and day dates as supplied | I-2: voice note | I-3: any owner statements, acceptances, or overrides, with dates]

FACT LEDGER
[ledger table: F rows, plus D rows for any calendar derivation]

DAY 1: [weekday, date]
Draft: [text]
Lead fact: [F-ID] | Sources: [F-IDs, plus I or D IDs for any calendar wording]
Flags: [none or UNVERIFIED lines]
Status: [READY, HOLD, or OWNER-ACCEPTED]

[repeat per day]

OPEN DAYS (if any): [days left open and why]

APPROVAL CHECKPOINT: [checkpoint text]
```

## Self-lint (run before delivering, PASS or REVISE)

- [ ] P-1 Sources fetched: every source was fetched with TinyFetch,
      failures and partials recorded, nothing used from a snippet
- [ ] P-2 Ledger complete: every factual claim in every draft has
      a ledger row and a source line, F rows for fetched facts,
      I rows for owner inputs, D rows for calendar derivations,
      with the three kinds never blurred
- [ ] P-3 Conflicts handled: disagreements use only agreed facts or
      are dropped and noted
- [ ] P-4 No invented facts: no date, price, count, name, or result
      appears in a draft unless it is in the ledger, and no draft
      implies a fact (fresh, local, in stock, popular) the ledger
      does not state
- [ ] P-5 No fake social proof: every testimonial, review, quote,
      count, or outcome claim traces to exact text in a fetched
      source, cited in the ledger. No owner-supplied exception.
      Anything else uses the placeholder and stays undrafted
- [ ] P-6 Honest count: draft count matches what sources support,
      open days stated, no padding
- [ ] P-7 Voice clean: banned words absent, no invented brand history
      or offers, missing voice note declared
- [ ] P-8 Flags visible: every unsupported item carries an
      [UNVERIFIED: reason] flag or was dropped, and every flagged
      draft is HOLD, or OWNER-ACCEPTED only where a dated written
      override is recorded in the ledger, with its flag still
      visible
- [ ] P-9 Length and format: drafts fit the stated limit, output
      follows the format above
- [ ] P-10 Approval gate: output ends at the approval checkpoint,
      nothing published, scheduled, or sent
- [ ] P-11 Distinct leads: no two drafts share a lead fact, and no
      supporting fact appears in more than 2 drafts or leads more
      than one
- [ ] P-12 Freshness handled: every time-sensitive fact's page
      date is recorded; every stale-risk fact carries its
      UNVERIFIED flag and its draft is HOLD, unless the flag
      cleared by a dated fetched source (new F row) or the draft
      is OWNER-ACCEPTED with its flag still visible and its
      acceptance recorded. No owner statement cleared a flag

## Out of scope

This skill does not publish, schedule, design graphics, reply to
comments, or run ads. It produces a researched draft bank and stops.
What the owner does with approved drafts is a separate workflow.

## Worked examples

See examples.md in this package for four full runs: a clean 7-day
bank with seven distinct lead facts, a thin source set with an
honestly smaller bank, a conflict case where a claim is dropped,
and a stale-source case where a draft carries a real UNVERIFIED
flag and is marked HOLD. All examples are synthetic test fixtures:
their source content is stated inside each example as the given
input, so a reviewer can check every draft against its stated
fixture input. They are not records of real fetches.
