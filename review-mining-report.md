# Day 15: Review Mining Report

Business Automation with AI Advent - Tool: TinyFish

Owners read reviews one at a time and remember the loudest one. This routine fetches the public review pages it can find for a stated period, yours and your top competitors', then counts repeated themes exactly in what was fetched, with a deterministic counter. Your half becomes a fix list. The competitor 1 to 3 star half becomes an advertise against list: the weaknesses customers already complain about, which your marketing can honestly answer. The counter does the numbers. The AI layer only clusters themes and writes the words.

Scope fence: Two labelled halves, always kept separate: your own reviews become a fix list, competitor low star reviews become an advertise against list. The halves never mix.

Time, measured not promised: in the builder's live test run on 2026-12-04, one TinyFish collection pass for this workflow (the searches and fetches in its test log) completed in under 1 minute of tool time. Doing the same collection by hand means opening and reading each source page yourself. No specific manual time is claimed, because it was not measured.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/review-mining-report/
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
   Tell the user what this routine does and what it produces (see
   the introduction above and the output format below), and how the
   standing stack works: TinyFish collects from the public web, the
   deterministic tool in the runner does the numbers, the AI layer
   writes words only, and the owner approves. Also tell them what it
   will NOT do: it never posts anything, never contacts anyone,
   never edits anything, never submits anything, and never opens
   anything behind a login. It drafts and reports only.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs. If they want changes,
   collect them, restate them back, and apply them to how you run
   the steps below. If they say continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades, and the town.
   - Up to three competitor names, exactly as they trade.
   - The period to mine: a start and end date you state. Every count in the output carries this date range and a denominator.
   - Your public review page links, if you have them. If not, they are found with TinySearch.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. The deterministic
   tool's numbers stand: never invent a price, a count, a deadline,
   or a score, and never override a deterministic result. End by
   handing the output to the user for approval.

## Who this is for

A shop owner who wants to know what customers actually repeat, in counts, not what one loud review said.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- The intake answers above, in your own words
- Time to review the output and act on it, at your own pace

## The routine

1. **Collect with TinyFish.** TinySearch for public review pages, yours and each competitor's, then TinyFetch the pages found. Only pages actually fetched are counted, and the report covers fetched pages only. Keep only reviews inside the stated period. Public web only: if a page sits behind a login, skip it and note it as HELD.
2. **Count with the N-Gram Theme Counter.** The runner's deterministic counter does the numbers: it dedupes identical review texts first, then counts repeated one and two word themes, and reports every count with its denominator (reviews counted) and the date range. Your reviews and competitor reviews are counted separately, and competitor counting uses 1 to 3 star reviews only.
3. **AI clusters words only.** Via the Step 2 handoff, the AI clusters the counted themes into plain topics, names the strongest evidence backed fix from your half, and drafts one safe advertising claim from the competitor half, each with a supporting quote from the fetched reviews. Quotes are trimmed to the theme they support, reviewer labels are kept only exactly as publicly displayed on the review page, and any other personal data that appears inside a review text (a full name beyond the displayed label, a phone number, an address) is redacted from every quote before it enters the report. It never changes a count and never quotes a review that was not fetched.
4. **Hand over two labelled halves.** Half 1 is your fix list. Half 2 is the advertise against list. You approve every fix and every claim yourself. This workflow never posts a review reply and never contacts a reviewer or a competitor.

## Why this works

One loud review is an anecdote. A theme that repeats across many counted reviews is a pattern worth money, and the denominator in the output is what separates the two. Exact counts with a denominator stop both overreacting and underreacting.

## Output format (exactly this)

One dated report:
- Business, competitors, stated period (start and end dates), and the pages fetched.
- Denominators: your reviews counted after dedupe, competitor 1 to 3 star reviews counted after dedupe.
- HALF 1, YOUR FIX LIST: themes counted in your reviews, each with exact count and denominator, ranked by count, plus the strongest evidence backed fix with a supporting quote.
- HALF 2, ADVERTISE AGAINST LIST: themes counted in competitor 1 to 3 star reviews, each with exact count and denominator, ranked by count, plus one safe advertising claim draft with a supporting quote.
- Any review page that could not be fetched, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never contacts anyone, never edits anything, never submits
anything, and never sends anything. It never posts a reply, never contacts a reviewer or a competitor, and never turns a competitor complaint into a claim your own reviews contradict. The owner
approves every item and acts personally, from their own accounts.
If a page sits behind a login, mark it HELD and skip it. If a fact
cannot be verified against a live fetched page, mark it HELD in
the output instead of guessing.
