# Day 6: No-Show Watch

Business Automation with AI Advent · Tool: TinyFish

Across 105 studies, the average no-show rate runs about 23% of
booked appointments (Dantas et al., Health Policy, 2018). Some of
that loss sits in plain sight: open slots on your own public booking
page that nobody noticed in time to fill. This watch reads that page
every morning and flags the same-day and next-day gaps, so the owner
gets one list, early enough to act on.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/no-show-watch/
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
   Tell the user: this routine fetches their public booking page
   every morning, reads the slots the public can see, and flags the
   same-day and next-day gaps: open slots sitting inside their busy
   hours, and slots that freed up since the last check. Also tell
   them what it will NOT do: it never sees their private bookings,
   never knows who booked, never messages a client, and never opens
   anything behind a login. The owner reads the morning list and
   decides what to do with each opening.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs (for example: a different
   morning time, different busy hours, a longer or shorter slot
   worth flagging). If they want changes, collect them, restate them
   back, and apply them to how you run the steps below. If they say
   continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades, and the town.
   - The link to the public booking page (Booksy, Square, or wherever
     the public books), if they have it. If not, you will find it
     with TinySearch.
   - Their busy hours: the days and hours when an open slot is worth
     filling.
   - The shortest gap worth flagging. The default is any open slot of
     30 minutes or more inside busy hours, today or tomorrow.
   Do not assume any example business from this file or anywhere
   else, and do not run the watch until these answers are in.
5. **Only then run the workflow.** Follow the morning routine below
   exactly and produce the output in the format given. End by handing
   the morning list to the user. Nothing is posted, contacted, or
   sent, by you or by this workflow, ever.

## Who this is for

An appointment business with a public booking page: a salon, a
barber, a clinic, a trainer, anyone whose day is sold in slots. The
gaps are already public. This just makes sure the owner sees them
before the day starts, not after it ends.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- Your public booking page, the one customers book from
- Your busy hours, in plain words
- Two minutes each morning to read the list

## The morning routine

1. **Find the page.** If the owner gave the booking page link, use
   it. If not, TinySearch for the business's public booking page.
   Public web only: if a page sits behind a login, skip it and note
   it as HELD. Never work around a login wall.
2. **Fetch the page.** TinyFetch the public booking page and read the
   slots the public can see for today and tomorrow.
3. **Flag the gaps.** An open slot is worth flagging when it falls
   inside the owner's busy hours and runs at least as long as the
   shortest gap they set. Same-day gaps come first, then next-day.
4. **Spot the freed slots.** Compare today's fetch with the last
   check. A slot that is open now and was not open then is marked
   FREED UP. Keep each day's fetch so tomorrow has something to
   compare against.
5. **Hand over the morning list.** One list, soonest first, in the
   output format below. What happens next stays with the owner: post
   the opening publicly, or offer it to a waitlist they already keep.
   This workflow posts nothing and contacts no clients.

## Why morning

A gap noticed at the start of the day can still be filled. The same
gap noticed at noon is usually gone for good. The public page shows
the openings either way; the only question is whether the owner sees
them in time.

## Output format (exactly this)

One dated morning list:
- Business, date, and the public booking page that was fetched.
- The busy hours used for this run.
- Same-day gaps: start time, service name and length where the page
  shows them.
- Slots marked FREED UP since the last check.
- Next-day gaps, same detail.
- Any booking page that could not be fetched, marked HELD with the
  reason.

## Hard stop

This workflow watches the public page only. It never logs in, never
sees private bookings, never learns who booked or why a slot is open,
never messages a client, and never posts anything. The owner reads
every list and acts on it personally. If the booking page cannot be
verified against a live fetched page, mark it HELD in the list
instead of guessing.

Try TinyFish: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
