# Day 8: Quote Price Guard

Business Automation with AI Advent · Tool: TinyFish

The quote went out at the sale price. The customer said yes 2
weeks later. The sale ended on day 9, and the margin came out of
the contractor's pocket. Quotes go quiet, and the prices inside
them expire quietly too. This guard re-checks every priced item
in your open quotes against the live supplier page, once a week.
Anything that moved, up, down, or out of stock, gets flagged
with the old number next to the new one. Then the follow-up
writes itself, with honest pricing, while there is still time to
send it. The digest shows one number owners actually care
about: dollars at price risk.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/quote-price-guard/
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
   Tell the user: this routine takes the priced items from their
   open quotes, finds each item's supplier page, fetches the live
   price and stock status, and flags every change with the old
   price beside the new one. It totals the dollars at price risk
   and drafts a follow-up with honest pricing. Also tell them what
   it will NOT do: it never opens their quoting or accounting
   system, never contacts a customer or a supplier, and never
   sends the follow-up. It reports and drafts only. The owner
   reads the digest and sends personally.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs (for example: a different
   check day, more or fewer quotes on the list, or skipping the
   follow-up draft). If they want changes, collect them, restate them
   back, and apply them to how you run the steps below. If they say
   continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades, and the town.
   - The open quotes to guard, and for each one, the priced items:
     item name, the quoted price, and the quantity if the quote has
     one. The owner copies these from the quote; you never open a
     private system to get them.
   - For each item, the supplier name or the supplier page link, if
     they have it. If not, you will find the page with TinySearch.
   - The customer's first name, if they want a follow-up drafted for
     a quote. Optional.
   Do not assume any example business from this file or anywhere
   else, and do not run the check until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   digest to the user. Nothing is sent, contacted, or posted, by you
   or by this workflow, ever.

## Who this is for

A contractor, or any owner whose quotes stay open for days or
weeks while supplier prices move underneath them. The risk is
already public, on the supplier's own page. This just checks it
before the customer says yes.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- Your business name and town
- Your open quote items, with the price quoted for each one
- A few minutes to read the digest

## The routine

1. **Collect the priced items.** From the owner's list: item,
   quoted price, quantity, and the supplier if known. One row per
   item, per open quote.
2. **Find each supplier page.** TinySearch by item and supplier
   name for the page where that item is sold. If the owner gave
   the link, use it. Public web only: if a price sits behind a
   login, mark the item HELD. Never work around a login wall.
3. **Fetch each supplier page.** TinyFetch every page and read the
   current price and the stock status exactly as the page shows
   them. If a price is not on the fetched page, leave it blank in
   the digest. Never estimate a price.
4. **Flag the moves.** Compare live against quoted for every item:
   UP, DOWN, OUT OF STOCK, or NO CHANGE, with the old number next
   to the new one and the line difference (the price move times
   the quantity) for each flag.
5. **Total the dollars at price risk.** Sum the UP lines across
   all the open quotes, and note the OUT OF STOCK lines the owner
   would have to source elsewhere. That one total leads the
   digest.
6. **Draft the follow-up.** For any quote with dollars at risk,
   draft the customer follow-up with the honest pricing, in the
   owner's voice, ready to send. The workflow sends nothing; the
   owner reviews and sends.
7. **Re-run weekly.** Same items, same pages. Quotes the customer
   accepted or let expire come off the list; new quotes join it.

## Why weekly

A sale can end the day after a quote goes out, and a customer
can say yes 2 weeks later. A weekly check catches the move while
the follow-up can still be honest and early, instead of an
apology after the job starts.

## Output format (exactly this)

One dated digest:
- Business, town, and date.
- One line per priced item: item, quoted price, live price
  exactly as shown on the fetched page, the flag (UP, DOWN, OUT
  OF STOCK, or NO CHANGE), and the line difference.
- Dollars at price risk: one total, with the lines that make it
  up.
- A follow-up draft for each quote with dollars at risk, ready
  for the owner to send.
- Any supplier page that could not be fetched, marked HELD with
  the reason.

## Hard stop

This workflow reads the public web only. It never logs in, never
opens a quoting or accounting system, never contacts a customer
or a supplier, and never sends a follow-up. It never invents a
price or a stock status: if a price is not on a fetched page, it
does not go in the digest. The owner reads every digest and
sends every follow-up personally. If a supplier page cannot be
verified against a live fetched page, mark the item HELD in the
digest instead of guessing.

Try TinyFish: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
