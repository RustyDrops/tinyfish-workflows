# Day 12: Storefront Fix List

Business Automation with AI Advent - Tool: TinyFish

Your own site drifts quietly: last season's hours on one page, an old price on another, a seasonal page still live months later, a link that died in a redesign. Customers find the stale page, not the correct one. This routine sweeps your own public storefront and site pages in one pass and hands you a single ranked fix list, so one sitting fixes the worst of it first.

Time check: reading every page of your own site and cross checking hours, prices, and links by hand takes about 3 to 4 hours. This routine does the sweep and ranking in about 25 minutes of agent time, plus about 20 minutes of owner time to work through the top of the fix list.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/storefront-fix-list/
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
   - Your website or storefront address, exactly as customers use it.
   - Your source of truth: correct opening hours for each day, phone, address, and open or closed status. Prices are checked against the source you name.
   - Any page you already suspect (an old seasonal page, a services page from before a redesign).
   - What counts as seasonal for you, and when seasonal pages should come down.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   output to the user. Nothing is posted, contacted, edited, or
   sent, by you or by this workflow, ever.

## Who this is for

A business owner with their own website or online storefront who has not read every page of it recently, and suspects parts of it no longer match reality.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your website or storefront address
- Your source of truth: correct hours, phone, address, and current prices or a note of where the correct versions live
- About 30 minutes for the first run, less after that

## The routine

1. **Map your own pages.** TinySearch for your site, then TinyFetch the home page and follow the public pages a customer would visit: services or products, prices, hours or visit page, contact, booking, and any seasonal pages still indexed. Public web only: if a page sits behind a login, skip it and note it as HELD.
2. **Check each page against the source of truth.** On every fetched page, compare hours, phone, address, open or closed status, and prices against the source of truth. Record the page URL, the field, what the page says, and what the source of truth says. Formatting differences alone (spacing, abbreviations) are no-action and never counted as fixes.
3. **Catch broken and stale pages.** Flag links on fetched pages whose target returns a dead page, seasonal pages still live after the owner's stated end date, and pages that contradict each other even when one of them matches the source of truth.
4. **Rank one fix list.** Rank by customer impact: wrong hours or open or closed status first, then wrong phone, then wrong prices, then wrong address, then dead links, then stale seasonal pages. One list, worst first, no duplicates.
5. **Hand over the fix list.** The owner (or their web person) makes every fix in their own accounts. This workflow never edits a page, never logs in, and never contacts a host or a directory.

## Why this works

Customers trust the page they land on, not the page you meant them to land on. A stale seasonal page or one wrong closing time quietly costs bookings for months. One ranked sweep makes the fix session short because the worst items are already at the top.

## Output format (exactly this)

One dated report:
- Business, date, source of truth used, and the pages fetched.
- Pages checked, fixes flagged by rank, and no-action formatting differences counted separately.
- One entry per fix: impact rank, page URL, field, what the page says, what the source of truth says, and the evidence behind the flag.
- Dead links and stale seasonal pages listed with the page that links to them or the stated end date they passed.
- Any page that could not be fetched, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never contacts anyone, never edits anything, and never sends
anything. It never edits a page, never logs in to a site or a directory, and never contacts a host. The owner approves every item and acts
personally, from their own accounts. If a page sits behind a login,
mark it HELD and skip it. If a fact cannot be verified against a
live fetched page, mark it HELD in the output instead of guessing.
