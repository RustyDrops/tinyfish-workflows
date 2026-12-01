# Day 3: Stale Sign Check

Business Automation with AI Advent · Tool: TinyFish

Sweep your business listings across the web, flag where the info no
longer matches, fix it, and recheck.

## Who this is for

Any business with a physical location or posted hours. If your hours,
address, or phone number changed in the last year, some directory
somewhere almost certainly still shows the old one, and it is sending
customers to a locked door.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- Your correct current details, written down once: business name,
  address, phone, hours, website
- 30 to 45 minutes

## Steps

1. **Write down your source of truth.** One short list with your exact
   current name, address, phone, hours, and website. Every comparison
   in this routine is against this list, not against memory.
2. **Search for your listings with TinySearch.** Run your business name
   plus your town, then name plus address, then name plus phone. Note
   every directory, map, and review page that shows your details.
3. **Fetch each listing with TinyFetch** and record what it shows for
   address, phone, and hours, with the page URL and the date.
4. **Flag every mismatch** against your source of truth: old hours, a
   previous address, a wrong phone number, a closed location still
   marked open.
5. **Fix each listing at its source.** Claim or sign in to the listing
   where the directory allows it and correct the details. Where you
   cannot edit it directly, use that directory's correction or report
   flow.
6. **Recheck after the fixes land.** Re-run steps 2 to 4 a few days
   later and confirm the stale entries now match. Keep the dated list
   of what you found and fixed.

## Honest note

This check is best at catching your own sources contradicting each
other and at surfacing listings you forgot existed. It works quietly
in the background of a business's own housekeeping; it is not a lead
generation tool and it never contacts other businesses.

## Full package

The complete, tested package (Stale Sign Check, spec v32, with a
runnable build and a recorded live run) is in this repo:
[stale-sign-check](../stale-sign-check/)
