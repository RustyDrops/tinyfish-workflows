# Day 14: Buyer Signal Watch

Business Automation with AI Advent - Tool: TinyFish

Buyers ask for help in public every day: "looking for", "who do you use for", a town and a service. Those asks are scattered across Reddit, X, LinkedIn, and local groups, and by the time an owner finds one by hand, the thread is usually cold. This watch sweeps the owner's buyer phrases daily, shortlists the real asks, and drafts a helpful reply in the owner's voice. The owner approves and posts every reply personally. Nothing auto-posts, ever.

Time check: checking Reddit, X, and LinkedIn for buyers by hand can take about 2 hours a day, 5 days a week, which is 520 hours a year. This watch does the daily sweep and shortlist in about 15 minutes of agent time, plus about 10 minutes of owner time to review the shortlist, approve the drafts, and post the replies they choose.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/buyer-signal-watch/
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
   - Your 5 to 10 buyer phrases: the exact words your buyers type when they are looking for what you sell, for example "looking for" plus your service, or "who do you use for" plus your service.
   - Your service area: the towns, region, or "online anywhere" your business actually serves.
   - Your competitors to exclude: names or handles whose posts should never land on your shortlist, plus your own posts.
   - A few samples of how you write replies, so drafts sound like you. If you have none, say so and the drafts will use a plain helpful tone you can correct.
   - What a helpful reply looks like for you: answer first, offer second. No hard sell, no discount pitch, unless you say otherwise.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   output to the user. Nothing is posted, contacted, edited, or
   sent, by you or by this workflow, ever.

## Who this is for

A solo operator, coach, consultant, or local service business owner whose buyers ask for recommendations in public threads, and who cannot spend 2 hours a day hunting those threads by hand.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your 5 to 10 buyer phrases
- Your service area and competitor exclusion list
- About 30 minutes for the first run, less after that

## The routine

1. **Sweep the buyer phrases daily.** For each of the owner's 5 to 10 buyer phrases, run TinySearch on the public web. Public web only: if a result sits behind a login wall, skip it and note it as HELD. Never work around a login wall.
2. **Fetch the candidate threads.** TinyFetch the promising results and read what the poster actually asked. A search title alone is never enough to shortlist an ask.
3. **Shortlist the real asks.** Keep a thread only if all of these hold: it is a genuine ask from a potential buyer (not an article, listicle, or another seller marketing), it is in or relevant to the owner's service area, and it is not posted by a competitor or by the owner. Record the reason for every rejection you are unsure about instead of guessing.
4. **Draft a helpful reply for each shortlisted ask.** Draft in the owner's voice from their samples: answer the question first, be genuinely useful, mention the owner's service only where it honestly fits. One draft per ask, tied to that thread's URL.
5. **Hand over the daily shortlist.** The owner reviews, edits, approves, and posts every reply personally, from their own accounts. This workflow never posts a reply, never messages a poster, and never contacts anyone.

## Why this works

A public ask is the warmest lead a small business gets: the buyer named the problem, the place, and the timing. The only problem is finding it while the thread is still alive. A daily sweep with a strict shortlist turns 2 hours of hunting into a 10 minute review, and the reply still comes from the owner, in the owner's voice.

## Output format (exactly this)

One dated shortlist:
- Sweep date, the buyer phrases used, and the date threads were fetched.
- Threads found, threads shortlisted, and threads HELD.
- One entry per shortlisted ask: platform, poster handle as shown, the ask in the poster's own words (short quote), service area match, thread URL, thread date as shown, and the draft reply in the owner's voice.
- Threads rejected and why, in one line each (wrong area, competitor, marketing content, not an ask).
- Any thread that could not be verified against a live fetched page, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never contacts anyone, never edits anything, and never sends
anything. It never replies to a thread, never messages a poster, and never follows or engages an account. The owner approves every draft and posts
personally, from their own accounts. If a page sits behind a login,
mark it HELD and skip it. If a fact cannot be verified against a
live fetched page, mark it HELD in the output instead of guessing.
