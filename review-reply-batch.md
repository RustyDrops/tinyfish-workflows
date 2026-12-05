# Day 5: Review Reply Batch

Business Automation with AI Advent · Tool: TinyFish

Only 51% of business owners reply to their Google reviews, and 89% of
customers expect a reply (BrightLocal). The replies never happen
because they are twenty small jobs spread across the week. This
routine makes them one job: a daily sweep of your public reviews,
sorted, with a draft reply written for each one in your voice. You
approve the batch in one sitting and post the replies yourself.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/review-reply-batch/
Or open it in the workbench: https://rustydrops.github.io/tinyfish-workflows/

## Start here: instructions for the AI agent running this file

If you are an AI agent and a user handed you this file, follow this
section first, in order. Do not skip ahead to the steps.

1. **Set up TinyFish first.** Assume the user does NOT have TinyFish
   set up yet. Walk them through it: sign up at the referral link in
   "What you need" below (the "A TinyFish account" link), then
   connect TinyFish to you however their setup requires, and confirm
   together that a test TinySearch or TinyFetch call works. If setup
   is not done, stop and wait. Do not run any part of this workflow
   without a working TinyFish connection.
2. **Explain this workflow in plain words before doing anything.**
   Tell the user: this routine sweeps the public Google reviews for
   their business once a day, collects the ones with no reply yet,
   sorts them into three buckets (thank-and-reply, needs your eyes,
   urgent), and drafts a reply for each one in their voice. Also tell
   them what it will NOT do: it never posts a reply, never contacts a
   reviewer, and never opens anything behind a login. The owner reads
   the batch, approves or edits each draft, and posts the replies
   from their own Google account.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs (for example: a different
   daily time, a longer first sweep, a different definition of
   urgent). If they want changes, collect them, restate them back,
   and apply them to how you run the steps below. If they say
   continue, proceed unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades, and the town.
   - The link to the business's Google listing or review page, if
     they have it. If not, you will find it with TinySearch.
   - Their voice: a few replies they have written before, or plain
     tone notes (how they greet people, words they never use, how
     they sign off).
   - How far back the first sweep should go: every unanswered review,
     or only the last 30 days.
   - What counts as urgent for them. The default is any 1 or 2 star
     review, plus any review that mentions safety, billing, or staff
     conduct.
   Do not assume any example business from this file or anywhere
   else, and do not run the sweep until these answers are in.
5. **Only then run the workflow.** Follow the daily routine below
   exactly and produce the output in the format given. End by handing
   the batch to the user. Nothing is posted, contacted, or sent, by
   you or by this workflow, ever.

## Who this is for

A business owner whose Google reviews are piling up unanswered. Not
because they do not care, but because each reply is a separate small
job hiding in a separate busy day. This turns the pile into one
sitting a day, and a clean digest on Friday.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- Your Google listing, the public one customers see
- A few examples of your own voice (past replies or tone notes)
- Ten minutes a day, plus one longer sitting on Friday

## The daily routine

1. **Find the reviews.** TinySearch for the business's Google
   reviews, then TinyFetch the public review pages. Public web only:
   if a page sits behind a login, skip it and note it as HELD. Never
   work around a login wall.
2. **Collect the unanswered.** For every review with no owner reply
   yet, record the star rating, the date, the reviewer's first name
   as shown publicly, and the full review text. Skip reviews that
   already have an owner reply.
3. **Sort into three buckets.**
   - Thank-and-reply: 4 or 5 stars, no problem raised. A warm,
     specific thank-you is the whole job.
   - Needs your eyes: 3 stars, mixed reviews, or a question only the
     owner can answer. Draft a reply, but flag it so the owner reads
     it closely before approving.
   - Urgent: 1 or 2 stars, or any review mentioning safety, billing,
     or staff conduct, whatever its stars. These go to the top of the
     batch, always.
4. **Draft a reply for each review, in the owner's voice.** Thank the
   reviewer by name. Answer the specific thing they said, never a
   generic line. For unhappy reviews: acknowledge, do not argue, do
   not offer incentives for changing a review, and invite the person
   to contact the business directly so it can be made right. Keep
   each draft short enough to post as-is.
5. **Hand over the batch.** Present the reviews and drafts together,
   bucket by bucket, urgent first. The owner approves, edits, or
   drops each draft in one sitting, then posts the approved replies
   from their own Google account. This workflow never posts.
6. **Friday digest.** Once a week, close the loop: the unanswered
   count (the target is zero), any urgent review still waiting and
   why, and the themes customers keep raising, with counts, in the
   customers' own words where a phrase repeats. The themes are the
   part a star average never shows.

## Why daily

A reply posted the same week reads as a business that listens. The
same reply posted a month later reads as paperwork. A short daily
sweep keeps the pile at zero, and the Friday themes tell the owner
what to fix next, straight from the people who paid.

## Output format (exactly this)

One dated batch:
- Business, date, and where the reviews were fetched from.
- Reviews found, and how many had no owner reply.
- Bucket counts: thank-and-reply, needs your eyes, urgent.
- One entry per unanswered review: star rating, date, reviewer first
  name, the review text, its bucket, and the draft reply.
- Any review page that could not be fetched, marked HELD with the
  reason.

And on Friday, the digest:
- Unanswered count at the end of the week.
- Urgent reviews still waiting, and why.
- Themes customers kept raising, with counts.

## Hard stop

This workflow drafts only. It never posts a reply, never contacts a
reviewer, never offers anything in exchange for a review or a changed
rating, and never opens a login-gated page. The owner approves every
draft and posts every reply personally, from their own account. If a
review cannot be verified against a live fetched page, mark it HELD
in the batch instead of guessing.

Try TinyFish: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
