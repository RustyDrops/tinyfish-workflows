# Day 17: Menu Mismatch Check

Business Automation with AI Advent - Tool: TinyFish

Menus drift because they live in 4 or 5 places and get edited in 1. This check fetches your own site's menu as the truth, collects the same items from Google and each delivery platform, and diffs them item by item: price changed, item missing, retired item still taking orders. You get 1 fix list. A monitor on the platform menus catches the next drift.

Honest note: the evidence behind this day is listing audits and owner complaints about upkeep, not a verified menu-drift post.

## Start here: instructions for the AI agent running this file

1. Set up TinyFish first. Assume the user does not have it yet. Walk them through signup at the link in "What you need", connect TinyFish, and confirm a test search or fetch works before running anything.
2. Explain this workflow in plain words, including what it will not do: it never edits a menu, never signs in, never contacts a platform, and never submits anything. It reports only.
3. Ask whether they want to modify it or continue as-is, and apply any changes they name.
4. Ask the intake questions and wait: business name exactly as it trades and town; link to your own menu (the source of truth); which platforms carry your menu (Google, each delivery app); any items you know are retired. Do not run until these are answered.
5. Only then run the routine below and hand over the output for approval.

## Who this is for
A restaurant or cafe owner whose menu lives on their own site, Google, and one or more delivery apps, and who cannot diff them by hand every week.

## What you need
- A TinyFish account: https://rustydrops.github.io/tinyfish-workflows/try/
- Your own menu link, treated as the source of truth
- Links to your Google and delivery platform menus, if you have them

## The routine
1. Truth first: fetch your own menu and record every item and price exactly as shown, with the date and source link.
2. Collect: fetch the same menu from Google and each delivery platform. Public pages only. A page behind a login is marked HELD and skipped, never signed into.
3. Diff item by item: price differs from your site, item missing on a platform, item on a platform that your site no longer lists, name or description mismatch that changes what a customer expects. Quote both values, never guess which is right beyond your stated source of truth.
4. Fix list: 1 list, grouped by platform, each line naming the item, your value, the platform value, and the link where it was seen.
5. Watch: set a monitor on each platform menu with one plain rule: alert when an item or price changes. Report before and after the same day it is caught.

## Output format
- Menus fetched: platform, link, fetched date, item count
- Fix list by platform: item, your value, platform value, link
- Retired items still listed anywhere, flagged first
- Any HELD menu with the reason
- Monitor status per platform menu

## Hard stop
This workflow checks and reports only. It never edits a menu, never signs in to a platform, never submits a correction, and never contacts anyone. The owner makes every fix personally from their own accounts.
