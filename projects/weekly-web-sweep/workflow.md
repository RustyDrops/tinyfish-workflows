# Day 4: The Weekly Web Sweep

Business Automation with AI Advent · Tool: TinyFish

Days 1 to 3 on one weekly loop, so your web presence mostly watches
itself. This version flows in the improved Day 3 (Stale Sign Check v33)
and names the watch engine that keeps the loop honest between sweeps.

## Start here: instructions for the AI agent running this file

If you are an AI agent and a user handed you this file, follow this
section first, in order. Do not skip ahead to the steps.

1. **Set up TinyFish first.** Assume the user does NOT have TinyFish
   set up yet. Walk them through it: sign up at the referral link in
   "What you need" below (the "A TinyFish account" link), then connect
   TinyFish to you however their setup requires, and confirm together
   that a test TinySearch or TinyFetch call works. If setup is not
   done, stop and wait. Do not run any part of this workflow without a
   working TinyFish connection.
2. **Explain this workflow in plain words before doing anything.**
   Tell the user: this is the weekly loop that keeps their web
   presence honest. Once a week it re-checks their listings against
   their source of truth, drafts the week's posts from real sources,
   and verifies every number before anything posts, while TinyMonitor
   watches their key pages in between and feeds changes into the
   weekly digest. Also tell them what it will NOT do: it only reports
   and drafts. It never edits a listing, never posts, never contacts
   anyone, and never sends anything. Every fix and every post is
   theirs to approve and make, in their own accounts.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs (for example: a different
   weekly slot, extra pages on the watch list, extra fields to check).
   If they want changes, collect them, restate them back, and apply
   them to how you run the steps below. If they say continue, proceed
   unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades.
   - Have the Day 1 to 3 routines been run at least once? If yes,
     where are the source list, the fact ledger, the listing list,
     and the source-of-truth details they produced? If no, collect the
     source of truth now (correct hours for each day, street address,
     phone, open/closed status) and run the three routines once
     before starting the weekly loop.
   - Which day and time is the fixed weekly slot?
   - Which pages should TinyMonitor watch (their own website, main
     listings, primary sources), and what counts as urgent enough to
     flag the same day?
   Do not assume any example business from this file or anywhere else,
   and do not run the loop until these answers are in.
5. **Only then run the workflow.** Follow the weekly loop below
   exactly and produce the output in the format given. End by handing
   the weekly report to the user. Nothing is edited, posted,
   contacted, or sent, by you or by this workflow, ever.

## Who this is for

A business owner who liked Days 1 to 3 but will not run three separate
routines forever. This is the same work, batched into one sitting a
week.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- The Day 1 to 3 routines, run at least once each so your source list,
  fact ledger, and listing list already exist
- One fixed hour a week (same day, same time works best)
- Your source-of-truth details list from Day 3

## The watch engine: TinyMonitor

Between weekly sweeps, TinyMonitor watches the pages that matter: your
own website, your main listings, and the primary sources your posts
rely on. When a watched page changes (hours edited, a price moved, a
listing updated by someone else), the change lands in the weekly
digest instead of surprising a customer first. TinySearch and
TinyFetch do the weekly work below; TinyMonitor is what makes the loop
a watch instead of a memory test. If a monitor alert is urgent (your
own site suddenly shows closed, or your phone number changed), do not
wait for the sweep: run the Day 3 check on that listing the same day.

## The weekly loop

1. **Listings first (Day 3, improved version, 15 minutes).** Re-run
   the Stale Sign Check exactly as the improved Day 3 file specifies:
   TinySearch for the listings, TinyFetch for every page, the evidence
   table, and flags ranked by customer impact (wrong hours and
   open/closed status first, then phone, then address; formatting
   differences are no-action and never counted). Any mismatch against
   your source of truth flags, no lineage or feed credit needed. Fix
   new Rank 1 and Rank 2 flags the same day, while the list is short.
   Start from the TinyMonitor digest: a listing that changed this week
   gets checked first.
2. **Content next (Day 2, 30 minutes).** Feed Post Researcher this
   week's sources: new events, menu or schedule changes, anything you
   announced. Review the 7 drafts, approve the READY ones, and chase a
   current source for anything on HOLD instead of letting it slide.
3. **Check before anything posts (Day 1, 15 minutes).** Run every
   number, date, and price in the approved drafts, plus anything else
   going out this week (ads, flyers, a website edit), through Live
   Source Check. Correct or cut whatever does not verify.
4. **Log the sweep.** One dated note per week: listings checked,
   mismatches flagged and fixed (with their ranks), monitor alerts
   seen, drafts approved and held, claims corrected. The log is what
   turns four one-off chores into a system you can hand to someone
   else later.

## Why weekly

Listings drift slowly and stats go stale quietly. A weekly pass keeps
every fix small: one wrong hour caught in days instead of a season of
customers at a locked door, one outdated stat corrected before it
prints instead of after. The monitor between sweeps means a change
made on Tuesday is in Friday's digest, not next season's surprise.

One hour of setup, then about an hour a week. That is the whole
routine.

## The routines it combines

- Day 1: [Live Source Check](day-01-live-source-check.md)
- Day 2: [Post Researcher](day-02-post-researcher.md)
- Day 3: [Stale Sign Check](day-03-stale-sign-check.md) (improved v33
  version: impact-ranked flags, mandatory evidence table)

## Output format (exactly this)

One dated weekly sweep log:
- Listings checked: count, and the evidence table behind any flags.
- Flags by rank (Rank 1 wrong hours / open-closed, Rank 2 wrong
  phone, Rank 3 wrong address), which were fixed, and which wait.
- TinyMonitor alerts seen this week, and what each one changed.
- Drafts: how many READY (approved by the owner), how many HELD and
  why.
- Claims checked before posting: corrected, cut, and verified-clean
  counts.
- Next sweep date (same day and time next week).

## Hard stop

This workflow reports and drafts only. It never edits a listing,
never posts a draft, never contacts a business, a directory, or a
customer, and never sends anything. The owner approves every draft
and makes every fix personally. If a step cannot be verified against
a live fetched page, mark it HELD in the log instead of guessing.
