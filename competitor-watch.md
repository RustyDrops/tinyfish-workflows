# Day 18: Competitor Watch

Business Automation with AI Advent - Tool: TinyFish

Hearing about a competitor's new offer from a customer means hearing it weeks late. This watch puts monitors on the pricing, services, and offer pages of your 3 to 5 closest competitors, tuned to flag a meaningful change and ignore copy edits. A price move, a new service, a weekday special: you see the exact terms the day they post. Once a month it lands in 1 table, their offer, price, rating, and review count beside yours. Nothing auto-reacts. Watching is the automation. Deciding stays yours.

## Start here: instructions for the AI agent running this file

1. Set up TinyFish first. Assume the user does not have it yet. Walk them through signup at the link in "What you need", connect TinyFish, and confirm a test search or fetch works before running anything.
2. Explain this workflow in plain words, including what it will not do: it never contacts a competitor, never posts, never signs in, and never changes your prices or offers. It reports only.
3. Ask whether they want to modify it or continue as-is, and apply any changes they name.
4. Ask the intake questions and wait: your business name and town; your 3 to 5 closest competitors by name; what counts as meaningful for you (price, new service, special offer, hours); your own current offer and price for the monthly table. Do not run until these are answered.
5. Only then run the routine below and hand over the output for approval.

## Who this is for
A local business owner who learns about competitor moves from customers, weeks after they happen.

## What you need
- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your competitor list, 3 to 5 names
- Your own pricing and offer pages, for the monthly comparison

## The routine
1. Baseline: fetch each competitor's pricing, services, and offer pages and record the exact terms shown, with date and source link. Fetch your own pages the same way.
2. Watch: set a monitor on each competitor page with one plain rule: alert on a price change, a new or removed service, or a new special offer with its terms. Ignore copy edits, photo swaps, and layout changes.
3. Alert: on a meaningful change, report competitor, what changed, before and after with exact terms, when it was caught, and the link. Never infer intent or recommend a reaction as fact; options, if any, are labelled as options for the owner.
4. Monthly table: 1 table, each competitor's offer, price, rating, and review count beside yours, every value dated and linked. A value that cannot be fetched that month is marked HELD, never carried forward as current.
5. Public web only: a page behind a login is marked HELD and skipped. Never sign in, never submit a form, never contact a competitor.

## Output format
- Baseline: competitor, pages fetched, terms recorded, date, links
- Change alerts: competitor, field, before, after, caught date, link
- Monthly comparison table with dated, linked values
- Any HELD page with the reason

## Hard stop
This workflow watches and reports only. It never contacts a competitor, never posts, never signs in, and never changes anything of yours. The owner decides every response personally.
