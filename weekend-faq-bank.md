# Day 10: Weekend FAQ Bank

Business Automation with AI Advent - Tool: TinyFish

Customers ask the same questions in reviews, in Q and A sections, and in forums, and most business FAQ pages answer questions nobody asked. This routine collects the real public questions, checks each answer against your live public pages, and hands you a ready FAQ bank with a source behind every answer, so a weekend hour turns it into a page that actually helps.

Time check: hunting questions across reviews, Q and A sections, and forums, then checking each answer against your own pages by hand, takes about 5 hours. This routine does the collection and checking in about 30 minutes of agent time, plus about 30 minutes of owner time on the weekend to approve the bank and publish it.

Run it in your browser, no agent needed:
https://rustydrops.github.io/tinyfish-workflows/projects/weekend-faq-bank/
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
   - The business name, exactly as it trades, and the town.
   - Your website, product, or booking page links, if you have them. If not, you will find them with TinySearch.
   - Topics to focus on, if any (prices, booking, parking, delivery, accessibility), or say all topics.
   - Any question you are tired of answering one by one. It goes to the top of the bank if a public source supports an answer.
   Do not assume any example business from this file or anywhere
   else, and do not run the routine until these answers are in.
5. **Only then run the workflow.** Follow the routine below exactly
   and produce the output in the format given. End by handing the
   output to the user. Nothing is posted, contacted, edited, or
   sent, by you or by this workflow, ever.

## Who this is for

A business owner whose website FAQ is thin, stale, or written from guesswork, and who keeps answering the same customer questions one at a time.

## What you need

- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your website or product page links, if you have them
- About 30 minutes for the first run, less after that

## The routine

1. **Collect real questions.** TinySearch for public questions about your business and your type of business: review questions, Q and A sections, and public forum threads. TinyFetch the pages. Record each question in the asker's own words, with the page it came from. Public web only: if a page sits behind a login, skip it and note it as HELD.
2. **Dedupe and count.** Group the same question asked in different words. The bank entry uses the clearest wording, keeps the count of how many times the question appeared, and lists the source pages.
3. **Check each answer against a live page.** For each question, TinyFetch your own public product, service, price, or policy page and write the answer only from what that page actually says. If no live page answers it, mark the entry HELD for the owner to answer, and never invent an answer.
4. **Write the bank entry.** One entry per question: the question, the checked answer in plain words, the source page URL behind the answer, and the ask count.
5. **Hand over the bank.** The owner reviews the bank and publishes what they approve, in their own accounts. This workflow never posts a question, an answer, or a page edit.

## Why this works

A FAQ built from real questions answers the doubts that actually cost sales, and a checked source behind each answer means the page stays true when prices or policies change. It also ends the same question arriving by phone, message, and email in the same week.

## Output format (exactly this)

One dated report:
- Business, date, and the question sources and answer sources fetched.
- Questions collected, duplicates grouped, and entries ready versus HELD.
- One entry per question: the question in clear wording, the ask count, the checked answer, and the source page URL behind the answer.
- Entries the owner must answer themselves, marked HELD with the reason no live page answered them.
- Any page that could not be fetched, marked HELD with the reason.

## Hard stop

This workflow drafts and reports only. It never posts anything,
never contacts anyone, never edits anything, and never sends
anything. It never posts a question or an answer, never edits a page, and never invents an answer a live page does not support. The owner approves every item and acts
personally, from their own accounts. If a page sits behind a login,
mark it HELD and skip it. If a fact cannot be verified against a
live fetched page, mark it HELD in the output instead of guessing.
