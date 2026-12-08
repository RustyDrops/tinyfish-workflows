# Day 8: Fake Review Shield

Business Automation with AI Advent · Tool: TinyFish

8 extortion contacts in 48 hours. That is what one Miami import
business got after fake 1-star reviews landed on its Google
profile, each one claiming a bait-and-switch that never happened,
each message offering removal for a price. Google has a dedicated
merchant-extortion report form for this pattern, but the report is
only as good as the evidence behind it, and the evidence goes stale
fast. This routine watches the business's public Google listing for
a sudden cluster of 1-star reviews, captures every flagged review's
text, date, and URL into one evidence packet, and preps the report
submissions for the owner's final click. The owner cross-checks the
reviewer names against real customers. That part stays with the
owner.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/fake-review-shield/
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
   Tell the user: this routine searches for their public Google
   listing, fetches its recent reviews, and checks for a sudden
   cluster of 1-star reviews. For every flagged review it captures
   the full text, the date, the reviewer name exactly as shown, and
   the URL, into one evidence packet, and it preps the text for
   Google's merchant-extortion report form. Also tell them what it
   will NOT do: it never submits a report, never replies to a
   review, never contacts a reviewer, and never opens anything
   behind a login. The owner cross-checks the names against real
   customers and makes the final click, personally.
3. **Ask: modify, or continue as-is?** Ask the user whether they
   want to modify this workflow before it runs (for example: a
   longer or shorter watch window, or extra review sites to check).
   If they want changes, collect them, restate them back, and apply
   them to how you run the steps below. If they say continue,
   proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades, and the town.
   - The link to their Google listing or review page, if they have
     it. If not, you will find it with TinySearch.
   - The window to watch: the recent reviews, or a specific date
     range they are worried about.
   - Anything they already received that offers to remove reviews
     for a price (a message, an email, a call). If it exists, ask
     them to keep it and note what it said. It is part of the
     evidence.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   packet and the prepped report to the user. Nothing is submitted,
   posted, or sent, by you or by this workflow, ever.

## Who this is for

A business owner whose listing just took a burst of 1-star reviews
that do not match any real customer, especially if messages offering
removal for a price followed. The reviews are public. This gathers
the proof while it is fresh and puts the report one click away.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- Your business name and town
- Your customer records, for the name cross-check
- A few minutes to review the packet and submit

## The routine

1. **Find the listing.** TinySearch for the business's Google
   listing or review page. If the owner gave the link, use it.
   Public web only: if a page sits behind a login, skip it and note
   it as HELD. Never work around a login wall.
2. **Fetch the recent reviews.** TinyFetch the listing and its
   review pages and read the recent reviews exactly as shown:
   stars, full text, date, reviewer name, and the link to each
   review. If a detail is not on the fetched page, leave it out of
   the packet. Never fill a gap from memory.
3. **Spot the cluster.** Flag a sudden cluster of 1-star reviews:
   several landing inside a short window, making similar claims, or
   claiming things this business does not sell or do. Write the
   pattern down in plain words: how many, over what span, and what
   repeats. A single unhappy review is not a cluster; say so if
   that is all you find.
4. **Build the evidence packet.** One entry per flagged review:
   full text, date, reviewer name exactly as shown, and URL. Add
   the pattern note and anything the owner saved about removal
   offers. The packet stands on its own: someone who never saw the
   listing should be able to follow it.
5. **Prep the report.** Google has a dedicated merchant-extortion
   report form for this pattern. Draft the report text from the
   packet: which reviews, what pattern, what the removal offers
   said. Prep one submission per flagged review where the form asks
   for it that way. Stop at ready-to-submit. The workflow never
   presses submit.
6. **Hand over for the cross-check and the click.** The owner
   checks each reviewer name against their real customer records,
   removes anything that turns out to be a genuine customer, and
   submits what is left, personally, in their own account. That
   judgment is the owner's, not the workflow's.
7. **Keep watching.** Re-run the fetch on a regular pass while the
   cluster is active, and add new flagged reviews to the packet
   with their dates and URLs, so the evidence stays current.

## Why speed matters

Extortion reviews do their damage while they are fresh and visible,
and the report lands better with dates, text, and links captured
before anything changes. The packet is the slow part done early:
gathered once, checked by the owner, ready when it is needed.

## Output format (exactly this)

One dated shield report:
- Business, town, and date.
- The cluster verdict: cluster found (with the pattern in plain
  words) or no cluster found.
- The evidence packet: one entry per flagged review, each with
  full text, date, reviewer name exactly as shown, and URL.
- Any removal-offer messages the owner saved, noted with dates.
- The prepped report text for Google's merchant-extortion form,
  ready for the owner's final click.
- The list of reviewer names still to cross-check against real
  customers.
- Anything that could not be fetched, marked HELD with the reason.

## Hard stop

This workflow reads the public web only. It never logs in, never
submits a report, never replies to a review, never contacts a
reviewer, and never edits a listing. It never invents a review, a
date, a name, or a URL: if a detail is not on a fetched page, it
does not go in the packet. The owner cross-checks every name and
makes the final click personally. If a listing cannot be verified
against a live fetched page, mark it HELD in the report instead of
guessing.

Try TinyFish: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
