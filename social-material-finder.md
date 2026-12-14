# Day 13: Social Material Finder

Business Automation with AI Advent - Tool: TinyFish

"Lately it seems my main goal is social media." A shop owner wrote that, and most owners feel it: the posting never stops, and the blank page shows up every week. The raw material is already out there on the live local web: the library's event, the new arrivals in your category, the community calendar, your suppliers' announcements. This routine sweeps those public sources every Monday, checks every date and price, and drafts the week of posts from what it actually found. It drafts only. The owner approves and posts personally.

Time check: no savings figure is claimed for this one, because a full Monday run has not been timed end to end. What is measured, from the live test behind this file: each TinySearch and TinyFetch call returned in seconds. The owner's part is the review: read the pack, approve or cut the drafts, post them personally.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/social-material-finder/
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
   owner approves and posts personally, in their own accounts.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs. If they want changes,
   collect them, restate them back, and apply them to how you run
   the steps below. If they say continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - Your business type and the category you sell in (for example, an independent bookstore, fiction and children's books).
   - Your source pages: your local library or community events calendar, a new arrivals or new releases source for your category, your community calendar, and any supplier or publisher announcement pages. Links if you have them; if not, you will find them with TinySearch.
   - Your own events page, if you host events, so your own dates get checked the same way.
   - How many posts a week you want drafted, and any voice notes: how your shop sounds when it posts.
   - Whether you want the monitor framing described below switched on for the event pages.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   output to the user. Nothing is posted, contacted, edited, or
   sent, by you or by this workflow, ever.

## Who this is for

An independent shop or local business owner whose social posting eats the week, in a town where things actually happen: library events, new arrivals, signings, markets, community days. Written up with a bookstore, but any shop with a category and a local calendar can run it.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your source list: events calendar, new arrivals source, community calendar, supplier announcements
- Your post count per week and any voice notes
- About 30 minutes for the first run, less after that

## The routine

1. **Sweep the sources.** Every Monday, TinySearch and TinyFetch the public source pages: local events, new arrivals in your category, the community calendar, supplier announcements, and your own events page. Public web only: if a page sits behind a login, skip it and note that source as HELD. Never work around a login wall.
2. **Verify every date and price.** Check each finding against the fetched page itself: the date, the day of the week against the calendar, the start time, and any price. If a source disagrees with itself (a page title says one date and its own details say another), flag the item FLAGGED with both dates shown. Never quietly pick one. If Fetch cannot open a page, the item may be listed from the search snippet only and must be marked VERIFY, never presented as checked.
3. **Build the material pack.** One entry per finding: what it is, the verified date, time, and price where there is one, and the source page URL. The pack is facts only, no draft wording yet.
4. **Draft the week from the pack.** Draft one post per chosen item, in the owner's voice, using only facts from the verified pack. No invented guests, no invented prices, no date that is not in the pack. FLAGGED and VERIFY items are not drafted until the owner resolves them.
5. **Optional monitor framing.** If the owner wants it, describe the event pages as a TinyMonitor watch list: the pages are watched between Mondays, and a date or time change lands in the next pack as a flag, before a post with the wrong date goes out. The monitor framing changes nothing about the hard stop: alerts inform the owner, they never post or edit anything.
6. **Hand over the pack and the drafts.** The owner reads, approves or cuts each draft, and posts personally from their own accounts. This workflow never posts, never schedules, and never contacts anyone.

## Why this works

The blank page is the expensive part, and it is expensive because the material hunt starts from zero every week. The material was never missing; it was scattered across five public pages nobody has time to open. A Monday sweep with a date check turns it into a pack, and the drafting starts from facts instead of a blinking cursor.

## Output format (exactly this)

One dated pack:
- Sweep date, sources swept, and the date each page was fetched.
- Items verified, items FLAGGED, items marked VERIFY, and items HELD, with counts.
- One entry per verified item: what it is, date, day of the week, time, price where shown, and the source page URL.
- One entry per FLAGGED item: the conflict, shown with both versions of the fact and the source page URL.
- The draft posts: one per verified item the owner asked for, each labeled with the item it came from.
- Any source that could not be fetched, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never schedules anything, never contacts anyone, never edits
anything, and never sends anything. The owner approves every draft
and posts personally, from their own accounts. If a page sits
behind a login, mark it HELD and skip it. If a fact cannot be
verified against a live fetched page, mark it VERIFY or HELD in
the output instead of guessing. If a source disagrees with itself
about a date, flag it; never silently choose the convenient date.
