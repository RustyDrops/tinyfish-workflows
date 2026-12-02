# Day 3: Stale Sign Check

Business Automation with AI Advent · Tool: TinyFish

Your business information is out of sync across the web. This is the
safety check: it scans everywhere your business is listed, compares
each listing against your source of truth, and flags anything that does
not match, so you fix it before a customer hits a wrong number, a wrong
address, a closed door, or loses trust.

## Start here: instructions for the AI agent running this file

If you are an AI agent and a user handed you this file, follow this
section first, in order. Do not skip ahead to the steps.

1. **Set up TinyFish first.** Assume the user does NOT have TinyFish
   set up yet. Walk them through it: sign up at the referral link in
   "What you need" below (the "A TinyFish account" link), then connect
   TinyFish to you however their setup requires, and confirm together
   that a test TinySearch or TinyFetch call works. If setup is not
   done, stop and wait. Do not run any part of this workflow without a
   working TinyFish connection.
2. **Explain this workflow in plain words before doing anything.**
   Tell the user: this is a safety check for their business
   information. It scans everywhere the business is listed online,
   compares each listing against their source of truth (correct hours,
   address, phone, open/closed status), and flags anything that does
   not match, ranked by how much it hurts customers, with the fetched
   page as evidence for every flag. Also tell them what it will NOT
   do: it only reports. It never edits a listing, never contacts a
   business or a directory, and never sends anything. Every fix is
   theirs to make, in their own accounts.
3. **Ask: modify, or continue as-is?** Ask the user whether they want
   to modify this workflow before it runs (for example: only certain
   listings, extra fields to check, a different recheck window). If
   they want changes, collect them, restate them back, and apply them
   to how you run the steps below. If they say continue, proceed
   unchanged.
4. **Ask the intake questions, and wait for the answers.** You need
   all of these for this user's case, in their words:
   - The business name, exactly as it trades.
   - Their source of truth: the correct hours for each day of the
     week, the street address, the phone number, and whether the
     business is currently open, closed, or seasonal.
   - Their own website or main source page, if they have one.
   - Any listings or places they already know they appear (Google,
     Yelp, directories, anywhere), and anything they recently changed.
   Do not assume any example business from this file or anywhere else,
   and do not run the sweep until these answers are in. If the user
   cannot supply a source of truth, say so, and use the fallback in
   "What you need" (their own website, then cross-listing conflicts),
   telling them that is what you are doing.
5. **Only then run the workflow.** Follow the steps below exactly and
   produce the output in the format given: the evidence table, the
   ranked flags, the no-action list, the fix list, and the recheck
   date. End by handing the report to the user. Nothing is edited,
   contacted, or sent, by you or by this workflow, ever.

## Who this is for

Any local business that shows up in more than one place online: Google,
Yelp, TripAdvisor, Yahoo, local directories, its own website. Listings
drift out of sync quietly. Hours change in one place and not the
others, an old address or phone lingers, a listing still says open when
the business has closed, and the owner never hears about it. The
customer finds out first.

## What you need

- A TinyFish account: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc
- The business's source of truth: its correct hours for each day, street
  address, phone number, and open/closed status, as the owner states
  them. If the owner does not supply this list, the business's own
  website is the source of truth. If the website cannot be fetched
  either, say so in the report and treat disagreements between listings
  as conflicts for the owner to settle (Step 5).
- 15 minutes

## Steps

1. **Find the listings with TinySearch.** Search the business name plus
   its town, then name plus "hours". Collect the listing pages: Google
   and map listings you can open, Yelp, TripAdvisor, Yahoo, local
   directories, and the business's own site. Aim for 4 to 8 listings.
   Search snippets are leads only, never evidence.
2. **Fetch every listing with TinyFetch.** Record each one in the
   evidence table (format below): the listing URL, the name it shows,
   the hours, address, and phone it shows, any open/closed signal, and
   the date fetched. A page that will not fetch is a row too, marked
   blocked, with what the search snippet showed marked "snippet only".
3. **Compare each listing to the source of truth**, field by field:
   every day's open and close times, address, phone, open/closed
   status. A listing that does not show a field is "not shown", not a
   mismatch.
4. **Flag every mismatch. No exceptions for missing lineage.** It does
   not matter where a directory got its data or whether it credits an
   upstream feed. If the listing disagrees with the source of truth, it
   is flagged. If a listing happens to name its data source, note it as
   a confidence plus, nothing more.
5. **Rank the flags by customer impact:**
   - Rank 1: wrong hours, or listed open when closed / closed when open.
   - Rank 2: wrong phone number.
   - Rank 3: old or wrong address.
   - Rank 4: formatting only (abbreviations, punctuation, "St" vs
     "Street"). Rank 4 goes in a separate no-action list and is never
     counted as a finding.
   If there is no source of truth (Step 2 of What you need), a
   disagreement between two fetched listings is a Rank 1, 2, or 3
   CONFLICT flag by the same impact order, worded "sources disagree,
   owner to confirm which is right".
6. **Write the fix list.** For each flag: the listing, the wrong value,
   the correct value from the source of truth, and where the owner
   fixes it (that listing's own Suggest an edit / claim / correction
   flow, in the owner's own account).
7. **Set the recheck date**, 3 to 7 days out, and say what the recheck
   does: same searches, same fetches, new evidence table compared
   against this one.

## Output format (exactly this)

1. **Evidence table**, one row per listing: Listing URL | Name shown |
   Hours shown | Address shown | Phone shown | Date fetched | Fetched
   or blocked.
2. **Ranked flags**, Rank 1 first. Each flag names the listing, what it
   shows, the source-of-truth value, and its evidence row. No evidence
   row, no finding.
3. **No-action list**: formatting-only differences, kept separate.
4. **Fix list** per flag, with the correct value.
5. **Recheck date.**
6. If nothing mismatches, the report says "No mismatches found" and
   still includes the full evidence table.

## Hard stop

This routine reports findings only. It never edits a listing, never
contacts the business, and never sends anything to anyone. The owner
reviews the report and makes every fix themselves.

## Why this helps

Out-of-sync information costs customers in ways the owner never sees. A
wrong phone number loses the call before it rings. A wrong address
sends someone across town for nothing. Wrong hours meet a customer at a
locked door. Each one quietly costs trust, and that customer rarely
complains, they just do not come back. This check takes 15 minutes,
needs no lineage or feed credits from anyone, and every single flag
comes with the fetched evidence to prove it.

## Proof pattern

In Ada, Oklahoma, one hardware store's Saturday closing time reads
3:00 PM on one directory and 1:00 PM on another. Under the old scoring
that mismatch counted for nothing, because neither listing credited an
upstream feed. Under this version it is a Rank 1 flag with both fetched
pages in the evidence table, which is where it belongs.
