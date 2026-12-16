# Day 16: Listing Change Watch

Business Automation with AI Advent - Tool: TinyFish

A one-time listing sweep fixes today. This standing watch catches tomorrow: suggested edits and platform drift that change your hours, phone, name, or open/closed status on public listings. It alerts the owner with before and after, same day. The owner accepts or reverts in their own account. It never edits a listing.

Honest note: the evidence behind this day is audits and guides, not a verified owner post.

## Start here: instructions for the AI agent running this file

1. Set up TinyFish first. Assume the user does not have it yet. Walk them through signup at the link in "What you need", connect TinyFish, and confirm a test search or fetch works before running anything.
2. Explain this workflow in plain words, including what it will not do: it never edits a listing, never signs in, never submits an edit, and never contacts a platform. It alerts only.
3. Ask whether they want to modify it or continue as-is, and apply any changes they name.
4. Ask the intake questions and wait: business name exactly as it trades and town; correct hours, phone, and address (the source of truth); links to your public listings if you have them. Do not run until these are answered.
5. Only then run the routine below and hand over the output for approval.

## Who this is for
A local business owner whose customers find them through Google, Yelp, Facebook, or Apple Maps, and who cannot check four listings every morning.

## What you need
- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your business name exactly as it trades, town, and the correct hours, phone, and address (your source of truth)
- Links to your public listings, if you have them

## The routine
1. Baseline: fetch each public listing page and record name, address, phone, hours, and open/closed status exactly as shown, with the date and source link. Compare against the source of truth and flag any existing mismatch first.
2. Watch: set a monitor on each listing page with one plain rule: alert when hours, phone, name, address, or open/closed status changes. Ignore cosmetic copy edits.
3. Alert: on a change, report before and after, which listing, when it was caught, and whether the new value matches or contradicts the source of truth. Never guess which is right; the owner decides.
4. Weekly proof: if nothing changed, send a short weekly report listing each listing checked and its current values, so silence means checked, not forgotten.
5. Public web only: if a listing page sits behind a login, mark it HELD and skip it. Never sign in, never submit an edit, never contact a platform.

## Output format
- Baseline table: listing, name, address, phone, hours, status, fetched date, link
- Change alerts: listing, field, before, after, caught date, matches source of truth yes/no
- Weekly proof report when quiet
- Any HELD listing with the reason

## Hard stop
This workflow watches and reports only. It never edits a listing, never accepts or reverts a suggested edit, never posts, and never contacts anyone. The owner acts personally from their own accounts.
