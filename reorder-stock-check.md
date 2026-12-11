# Day 11: Reorder Stock Check

Business Automation with AI Advent - Tool: TinyFish

Running out of a staple item is usually a surprise only because nobody re-checked the supplier page until the shelf was empty, and by then the price may have jumped too. This routine checks the public stock and price pages for your reorder list on a rhythm, flags anything out of stock or sharply up in price, and can be framed as a monitor so the check repeats instead of relying on memory.

Time check: opening every supplier page and checking a 12 item reorder list by hand takes about 2 hours each time. This routine does the search, fetch, and comparison in about 15 minutes of agent time, plus about 10 minutes of owner time to place the orders they choose.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/reorder-stock-check/
Or open it in the workbench: https://rustydrops.github.io/tinyfish-workflows/

## Start here: instructions for the AI agent running this file

If you are an AI agent and a user handed you this file, follow this
section first, in order. Do not skip ahead to the steps.

1. **Set up TinyFish first.** Assume the user does NOT have TinyFish
   set up yet. Walk them through it: sign up at the referral link in "What you
   need" below (the "A TinyFish account" link), then connect TinyFish
   to you however their setup requires, and confirm together that a
   test TinySearch or TinyFetch call works. If setup is not done,
   stop and wait. Do not run any part of this workflow without a
   working TinyFish connection.
2. **Explain this workflow in plain words before doing anything.**
   Tell the user, in plain words, what this routine does and what it
   produces (see the introduction above and the output format
   below). Also tell them what it will NOT do: it never posts
   anything, never contacts anyone, never edits anything, and never
   opens anything behind a login. It drafts and reports only. The
   owner approves and acts personally, in their own accounts.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs. If they want changes,
   collect them, restate them back, and apply them to how you run
   the steps below. If they say continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - Your reorder list: each item name, the exact product, pack size, and the supplier for each item.
   - Supplier page links, if you have them. If not, you will find them with TinySearch.
   - The price jump that should flag for you. The default is 10 percent or more since the last check (state your currency if it matters).
   - How often to run this: weekly, or on a set day. And whether you want the monitor framing described below switched on.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   output to the user. Nothing is posted, contacted, edited, or
   sent, by you or by this workflow, ever.

## Who this is for

A shop, maker, cafe, or service business owner with a regular reorder list from public supplier sites, who finds out about stock outs and price jumps at the worst moment.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your reorder list: item names and the supplier for each
- Supplier page links, if you have them
- About 30 minutes for the first run, less after that

## The routine

1. **Find each item's public page.** For each reorder item, TinySearch the named supplier's public site, then TinyFetch the public product page. Public web only: if a page sits behind a login or trade account wall, skip it and note that item as HELD. Never work around a login wall.
2. **Record stock and price as shown.** Record exactly what the fetched page shows: in stock, low stock, or out of stock wording as written, the live price, the pack size, and the fetch date. If the page shows no stock wording, say so instead of guessing.
3. **Compare with the last check.** Where a previous check exists, flag a price jump at or above the owner's threshold, and flag any move from in stock to out of stock. On the first run, this step builds the baseline instead.
4. **Optional monitor framing.** If the owner wants it, describe the same pages as a TinyMonitor watch list: the supplier product pages are watched between checks, and a stock or price change lands in the next check report instead of being discovered at the shelf. The monitor framing changes nothing about the hard stop: alerts inform the owner, they never place an order.
5. **Hand over the check report.** The owner places every order themselves, in their own supplier accounts. This workflow never orders, never pays, and never contacts a supplier.

## Why this works

A stock out found a week early is a routine order. The same stock out found at the shelf is a lost day of sales and an emergency order at a worse price. A short regular check, with a baseline, turns both surprises into a list.

## Output format (exactly this)

One dated report:
- Reorder list date, suppliers, and the date pages were fetched.
- Items checked, items fine, items flagged, and items HELD.
- One entry per flagged item: item, pack size, stock wording as shown on the page, live price, previous price where a baseline exists, the jump as amount and percent, and the supplier page URL.
- The baseline table for the next check: every item, its price, and its stock wording.
- Any item that could not be verified against a live fetched page, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never contacts anyone, never edits anything, and never sends
anything. It never places an order, never pays for anything, and never contacts a supplier. The owner approves every item and acts
personally, from their own accounts. If a page sits behind a login,
mark it HELD and skip it. If a fact cannot be verified against a
live fetched page, mark it HELD in the output instead of guessing.
