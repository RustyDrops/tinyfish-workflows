# Day 7: Review Gap Audit

Business Automation with AI Advent · Tool: TinyFish

A concrete contractor with 40 years in business has 2 Google
reviews. Not because customers are unhappy. Because nobody ever
asked. He is not unusual: 47% of small businesses have fewer than
20 reviews (BrightLocal). This audit shows an owner exactly where
they stand: a table of their business plus about 15 nearby
competitors, with rating, review count, and links, built for about
$1.60. Then it reads the phrases happy customers use about the
competitors at 80+ reviews, so the owner's own ask can use words
that already work. The audit re-runs monthly.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/review-gap-audit/
Or open it in the workbench: https://rustydrops.github.io/tinyfish-workflows/

## Start here: instructions for the AI agent running this file

If you are an AI agent and a user handed you this file, follow this
section first, in order. Do not skip ahead to the steps.

1. **Set up TinyFish first.** Assume the user does NOT have TinyFish
   set up yet. Walk them through it: sign up at the referral link in
   "What you need" below (the "A TinyFish account" link), then connect TinyFish
   to you however their setup requires, and confirm together that a
   test TinySearch or TinyFetch call works. If setup is not done,
   stop and wait. Do not run any part of this workflow without a
   working TinyFish connection.
2. **Explain this workflow in plain words before doing anything.**
   Tell the user: this routine searches for their Google listing and
   the competitors near them, fetches each listing, and builds one
   table with rating, review count, and link for each business. It
   then reads what happy customers say about the competitors at 80+
   reviews and turns those phrases into words for the owner's
   in-person ask. Also tell them what it will NOT do: it never posts
   anything, never contacts anyone, never edits a listing, and never
   opens anything behind a login. It reports only. The owner reads
   the audit and acts personally.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs (for example: a wider or
   narrower search area, a different trade label, or skipping the
   phrase reading). If they want changes, collect them, restate them
   back, and apply them to how you run the steps below. If they say
   continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades, and the town.
   - Their trade, in their words (for example: concrete contractor,
     hair salon, bakery).
   - The link to their Google listing or review page, if they have
     it. If not, you will find it with TinySearch.
   - Any competitor they already know by name. You will still search
     for the rest; the audit aims for about 15 competitors.
   Do not assume any example business from this file or anywhere
   else, and do not run the audit until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   audit to the user. Nothing is posted, contacted, or sent, by you
   or by this workflow, ever.

## Who this is for

A local business owner whose review count sits far below the shops
nearby, usually because nobody ever asked. The gap is already
public. This just puts it in one table, with the words that close
it.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- Your business name and town
- Your trade, in plain words
- A few minutes to read the table

## The routine

1. **Find your listing.** TinySearch for the business's Google
   listing or review page. If the owner gave the link, use it.
   Public web only: if a page sits behind a login, skip it and note
   it as HELD. Never work around a login wall.
2. **Find the competitors.** TinySearch by trade and town for the
   nearby businesses in the same line of work. Aim for about 15
   competitors. Keep the list to the same trade area; a business two
   towns away is not the gap.
3. **Fetch each listing.** TinyFetch every listing page and read the
   rating and the review count exactly as the page shows them, and
   keep the link. If a number is not on the fetched page, leave it
   blank in the table. Never estimate a rating or a count.
4. **Build the table.** One row per business: name, rating, review
   count, link. Rank by review count, highest first, and mark the
   owner's row. Add the gap in one line: the owner's count against
   the top competitor and the middle of the table.
5. **Read the phrases at the top.** For the competitors at 80+
   reviews, read the review text on the fetched pages and pull the
   exact phrases happy customers use: the words they repeat about
   timing, cleanup, price, staff, and the finished work. Quote them
   exactly as written. Do not paraphrase a quote and call it a
   quote.
6. **Hand over the audit.** The table, the gap line, the quoted
   phrases, and a short list of ask phrases built from those words,
   for in-person use. What happens next stays with the owner. This
   workflow posts nothing and contacts nobody.
7. **Re-run monthly.** Same searches, same table. The point is the
   movement: the owner's count against the same competitors, month
   over month.

## Why monthly

One audit is a snapshot. A monthly audit is a trend, and a trend is
what tells the owner whether the asking is working. The gap closes
in numbers, not vibes, or it does not close at all.

## Output format (exactly this)

One dated audit:
- Business, trade, town, and date.
- The gap table: one row per business (the owner plus about 15
  competitors), each with rating, review count, and link, ranked by
  review count with the owner's row marked.
- The gap in one line: owner count, top competitor count, middle of
  the table.
- Phrases from the competitors at 80+ reviews, quoted exactly, each
  with the business it came from.
- Ask phrases built from those words, for in-person use.
- Any listing that could not be fetched, marked HELD with the
  reason.

## Hard stop

This workflow reads the public web only. It never logs in, never
posts anything, never contacts a competitor or a reviewer, and never
edits a listing. It never invents a rating, a review count, or a
quote: if a number or a phrase is not on a fetched page, it does not
go in the table. The owner reads every audit and acts on it
personally. If a listing cannot be verified against a live fetched
page, mark it HELD in the audit instead of guessing.

Try TinyFish: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
