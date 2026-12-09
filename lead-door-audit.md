# Day 9: Lead Door Audit

Business Automation with AI Advent - Tool: TinyFish

A contact form link that 404s, a booking button that goes nowhere, a phone number that is not tappable: each one is a lead who tried and left. Owners rarely click their own doors from a customer's point of view. This routine checks the public lead entry points on your site and your competitors' sites, without ever submitting a form, and ranks the fixes by how many leads each broken door is likely costing.

Time check: clicking through your own site and competitor sites page by page and testing every door by hand takes about 3 hours. This routine does the search, fetch, and door checks in about 20 minutes of agent time, plus about 15 minutes of owner time to work through the ranked fix list.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/lead-door-audit/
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
   - Your website address, exactly as customers use it.
   - Two or three competitor website addresses, if you want their doors checked too. Optional.
   - Which lead doors matter most to you: contact form, booking link, phone link, quote request, or all of them.
   - Any page you already suspect (a booking page you redesigned, an old services page still in search results).
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   output to the user. Nothing is posted, contacted, edited, or
   sent, by you or by this workflow, ever.

## Who this is for

A local business owner whose enquiries come through a website contact form, a booking link, or a click to call phone link, and who has never audited those doors the way a customer hits them.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your website address
- Competitor website addresses, if you want the comparison (optional)
- About 30 minutes for the first run, less after that

## The routine

1. **Map the doors.** TinySearch for your site and each competitor site, then TinyFetch the home page and the main service, contact, and booking pages. List every lead door found: contact form link, booking link, phone link (tel link), quote or enquiry link, and email link. Public web only: if a page sits behind a login, skip it and note it as HELD.
2. **Test each door without entering.** For each door, fetch the page it points to. A door passes when its target page loads, is the right page (a booking link lands on booking, not a home page), and shows the expected next step. A phone link passes when the number on the page matches the number in the link. Never submit a form, never start a booking, never place a call.
3. **Record the failures.** For each failed door, record the page it sits on, the link text, the target URL, and what actually came back: dead page, wrong page, mismatched number, or a page with no working next step visible in the fetched content.
4. **Rank by lost lead impact.** Rank fixes in this order: a dead or wrong booking or contact target first (leads lost outright), a mismatched or missing phone link second, a buried or mislabeled door third (page loads but a customer cannot tell it is the way in). Competitor door failures are listed separately as market notes, never as fixes for you to make on their site.
5. **Hand over the fix list.** The owner (or their web person) makes the fixes in their own accounts. This workflow never submits a form, never starts a booking, and never edits a page.

## Why this works

Traffic is expensive to earn and cheap to waste. One dead booking link can quietly eat a month of enquiries while the owner blames the season. An audit from the customer's side finds the leak in one pass.

## Output format (exactly this)

One dated report:
- Business, competitors checked, date, and the pages fetched.
- Doors found per site, with type (form link, booking, phone, quote, email).
- One entry per failed door: page it sits on, link text, target URL, what came back, and its impact rank.
- Competitor failures listed separately as market notes.
- Fix list ranked by lost lead impact, highest first.
- Any page that could not be fetched, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never contacts anyone, never edits anything, and never sends
anything. It never submits a form, never starts a booking, never places a call, and never edits a page. The owner approves every item and acts
personally, from their own accounts. If a page sits behind a login,
mark it HELD and skip it. If a fact cannot be verified against a
live fetched page, mark it HELD in the output instead of guessing.
