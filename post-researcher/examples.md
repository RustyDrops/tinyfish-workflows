# Examples: Post Researcher, 7-Day Content Bank

All examples are SYNTHETIC TEST FIXTURES. They are not records of
real TinyFetch runs, and the .example URLs in them cannot be
fetched. Each fixture states its source content up front as the
given input, standing in for fetched content, so a reviewer can
check every ledger row and every draft against that stated input.
That draft-to-input traceability is what the fixtures demonstrate.
No fixture uses a real business, a real testimonial, or a measured
result.

---

## Example 1: Clean run, full 7-day bank

**Prompt to TinyAgent:**
> Use the 7-Day Content Bank skill. Sources: our bakery menu page,
> our hours page, and our Saturday market page. Voice: warm, plain,
> short sentences. Banned word: "best". Platform: short posts.
> Week: Monday to Sunday.

**Fixture source content (synthetic, the given input for this exercise):**
- Menu page: sourdough loaf $8, cinnamon rolls on Fridays only,
  gluten-free oat bread available daily, phone pre-orders for next
  day pickup, day-old loaves half price after 1 pm.
- Hours page: open Tuesday to Saturday, 7 am to 2 pm, closed Sunday
  and Monday.
- Market page: stall at the Saturday farmers market, 8 am to noon,
  card and cash accepted.
- Page dates: the bank week is Monday 2026-11-16 to Sunday
  2026-11-22 (fixture dates). All three pages show an updated
  date of 2026-11-16, inside that week (fixture input). That is
  what makes their time-sensitive facts usable without a
  stale-risk flag: the evidence is the fetched date, not anyone's
  assurance. The date is evidence the page was updated that day,
  not proof each fact was rechecked, and the example claims no
  more than that.

**Fact ledger (summary, with source URLs):**
Sources: https://bakery.example/menu ,
https://bakery.example/hours , https://bakery.example/market
(illustrative URLs for this example).
Input rows: I-1 Owner supplied week, Day 1 is Monday 2026-11-16
through Day 7 Sunday 2026-11-22 (owner supplied, not fetched).
I-2 Voice note as in the prompt. I-3: none, no owner statement
was needed or used, because freshness rests on the fetched page
dates above.
Derivation rows: D-1 From I-1 (Day 6 is Saturday) plus F6
(market stall runs Saturdays): the Day 6 draft may say the stall
is "today". D-2 From I-1 (Day 1 is Monday) plus F5 (closed
Mondays) plus F4 (opens Tuesday 7 am): the Day 1 draft may say
"closed today, reopen Tuesday at 7 am".
F1 Sourdough loaf is $8 (bakery.example/menu). F2 Cinnamon rolls
on Fridays only (menu). F3 Gluten-free oat bread available daily
(menu). F4 Open Tue to Sat, 7 am to 2 pm (bakery.example/hours).
F5 Closed Sun and Mon (hours). F6 Saturday market stall, 8 am to
noon (bakery.example/market). F7 Card and cash accepted at the
market stall (market). F8 Phone pre-orders for next day pickup
(menu). F9 Day-old loaves half price after 1 pm (menu).

**Output bank (7 drafts, each with a different LEAD fact):**
- Mon: "We are closed today. We reopen Tuesday at 7 am."
  Lead: F5. Support: F4. Calendar wording cites D-2.
- Tue: "Sourdough is $8 a loaf." Lead: F1. Support: none.
- Wed: "Gluten-free oat bread is available daily."
  Lead: F3. Support: none.
- Thu: "After 1 pm, day-old loaves are half price."
  Lead: F9. Support: none.
- Fri: "Cinnamon rolls: Fridays only."
  Lead: F2. Support: none.
- Sat: "We have a stall at the farmers market today, 8 am to
  noon. Card and cash are accepted there." Lead: F6. Support: F7.
  Calendar wording cites D-1.
- Sun: "Our regular hours are Tuesday to Saturday, 7 am to
  2 pm." Lead: F4. Support: none. (An earlier version opened this
  draft with "We are closed today", which made the closure fact
  the effective lead in two drafts and broke the distinct-lead
  rule it claimed to pass. Removed.)
One ledger fact is deliberately UNUSED: F8, phone pre-orders for
next day pickup. The sources never state when orders can be
placed, so a draft saying "pre-orders are open today" on a closed
day would imply an operational claim no source supports, and a
Sunday order under a next-day rule would land on closed Monday.
Earlier versions of this example made both mistakes, plus "fresh
this morning", "no special order needed", and "day-old shelf",
none of which are in the ledger. All were removed. That failure
history is why the skill has an explicit implication check and an
operational availability check in Step 4 and P-4. An unused ledger
fact is a success of those checks, not a gap in the bank.

Fixture lint: P-2 to P-12 PASS against the fixture inputs,
including P-11 distinct leads (7 different lead facts: F5, F1,
F3, F9, F2, F6, F4), P-4 implication and operational availability
checks, and P-12 freshness (fetched page dates inside the bank
week). P-1 is NOT DEMONSTRATED: a fixture performs no real fetch,
so no fixture in this file can claim it.

**Approval checkpoint for this bank (shown in full):**
> APPROVAL CHECKPOINT: These are drafts only. Nothing has been
> published, scheduled, or sent, and no draft may be used, posted,
> or scheduled by anyone until the owner approves that exact text.
> Reply with the day numbers you approve, edits you want, or
> "approve all" for the READY drafts. "Approve all" does not cover
> HOLD drafts, and covers an OWNER-ACCEPTED draft only where its
> recorded acceptance is shown. Any edit creates a new version
> that needs a fresh approval.

**What the skill did:** every price, day, and time came from the
ledger. The banned word never appears. No claim like "our customers
love" was added, because no source stated it.

---

## Example 2: Thin sources, honest smaller bank, one blocked day

**Prompt to TinyAgent:**
> Use the 7-Day Content Bank skill. Sources: 3 links, a pottery
> studio class page, an about page, and an old events page.
> Voice note: none supplied. Week: Monday to Sunday.

**Fixture source content (synthetic, the given input for this exercise):**
Sources: https://pottery.example/classes ,
https://pottery.example/about (illustrative URLs).
- Class page: beginner wheel class, Saturdays at 10 am, $45,
  materials included, booking link on the page. The bank week is
  Monday 2026-11-16 to Sunday 2026-11-22 (fixture dates), and
  the page shows a schedule date of 2026-11-16, inside that week
  (fixture input), so its time and price are dated, not
  stale-risk.
- About page: studio run by one potter, small classes, no class size
  number stated.
- TinyFetch on a third supplied link (an old events page) returned
  FETCH FAILED: page not found. Nothing was used from it.

**Output header (verbatim shape):**
> CONTENT BANK: Pottery studio
> Drafts: 4 of 7. The sources support 4. Three days are left open
> rather than padded.
> Voice: neutral and plain, no voice note supplied.
> Freshness: class page shows a schedule date of 2026-11-16,
> inside the bank week (2026-11-16 to 2026-11-22), so the class
> price and time meet the date rule and are READY. An owner
> statement alone would not have cleared them: without that
> page date, both would be flagged and HOLD.
> Sources fetched: 2 of 3. Failed: events page, not found.

**Fact ledger (summary, with source URLs):** the fixture facts
above are the ledger rows for this run, F rows from
pottery.example/classes and pottery.example/about, plus I-1
(owner supplied week, Monday 2026-11-16 to Sunday 2026-11-22).
The failed events page is recorded as FETCH FAILED, no F row.

**The 4 drafts, each with a different lead fact, use only:**
Saturday 10 am class (lead, Day 6), $45 with materials included
(lead, Day 2), beginner level (lead, Day 4), and a studio run by
one potter with small classes (lead, Day 1, both from the about
page). No draft claims a class size number, because none is
stated. Days 3, 5, and 7 are open.
Statuses: all 4 drafts READY (no flags). The blocked testimonial
day below has no draft and no status, by design.

**Approval checkpoint for this bank (shown in full):**
> APPROVAL CHECKPOINT: These are drafts only. Nothing has been
> published, scheduled, or sent, and no draft may be used, posted,
> or scheduled by anyone until the owner approves that exact text.
> Reply with the day numbers you approve, edits you want, or
> "approve all" for the READY drafts (Days 1, 2, 4, 6). There are
> no HOLD or OWNER-ACCEPTED drafts in this bank. Days 3, 5, and 7
> are open. Any edit creates a new version that needs a fresh
> approval.

**Blocked item:**
The owner asked in a follow-up for "a post with a happy student
quote". The skill returned that day undrafted:
> Day left open. [OWNER TO SUPPLY: one real student quote, with
> permission] No testimonial was invented.

Self-lint: P-5 and P-6 are the point of this example. A skill that
pads to 7 or invents the quote fails both.

---

## Example 3: Conflict case, claim dropped and flagged (REVISE path)

**Prompt to TinyAgent:**
> Use the 7-Day Content Bank skill. Sources: 3 links, a repair
> shop services page, its booking page, and its location page.
> Week: Monday to Sunday.

**Fixture source content (synthetic, the given input for this exercise):**
Sources: https://repairshop.example/services ,
https://repairshop.example/booking ,
https://repairshop.example/location (illustrative URLs).
- Services page: brake inspection listed as $29.
- Booking page: brake inspection listed as $39.
- Both pages agree: inspections take about 30 minutes, walk-ins
  welcome on weekdays.
- Location page: the shop is on Main Street, with parking behind
  the building.
- Page dates: the bank week is Monday 2026-11-16 to Sunday
  2026-11-22 (fixture dates). The services and booking pages
  show updated dates of 2026-11-17, inside that week (fixture
  input), so the agreed time-sensitive facts (30 minutes,
  weekday walk-ins) meet the date rule and are not stale-risk.
  The price is unusable for a different reason: the two dated
  pages conflict.

**Fact ledger (summary, handling notes):**
- Brake price: CONFLICT ($29 vs $39). Dropped from all drafts.
  Output note: "Price conflict between your two pages. No price was
  used. Fix one page and this can be re-run."
- Agreed facts used: about 30 minutes [ledger row], weekday walk-ins
  welcome [ledger row].

**Draft that survived:**
> "Brake inspection takes about 30 minutes, and weekday walk-ins
> are welcome." Sources: both pages. Flags: none.

**Bank size, stated honestly:** these three pages support 3
READY drafts, leading with the 30-minute fact, the walk-in fact,
and the Main Street location with parking behind the building.
Statuses: all 3 drafts READY (no flags; the conflicted price is
in no draft). The other 4 days stay open until the owner fixes
the price conflict or supplies another source. The output says
so, rather than stretching three facts across a week.

**Approval checkpoint for this bank (shown in full):**
> APPROVAL CHECKPOINT: These are drafts only. Nothing has been
> published, scheduled, or sent, and no draft may be used, posted,
> or scheduled by anyone until the owner approves that exact text.
> Reply with the day numbers you approve, edits you want, or
> "approve all" for the READY drafts. There are no HOLD or
> OWNER-ACCEPTED drafts in this bank. Four days are open, and the
> price conflict above must be fixed on one of the two pages
> before any price can be drafted. Any edit creates a new version
> that needs a fresh approval.

**Draft that was blocked in self-lint (shown so reviewers see the
REVISE path):**
> First draft wrote: "Brake inspection, just $29 this week."
> Self-lint P-3 REVISE: uses one side of a conflict and adds "this
> week", which no source stated. Draft removed, price dropped,
> conflict note added to the output.

**Lesson:** the skill would rather ship a bank with a visible hole
and a clear note than a confident post with a wrong price.

---

## Example 4: Stale-source case, a real UNVERIFIED flag and a HOLD

**Prompt to TinyAgent:**
> Use the 7-Day Content Bank skill. Sources: 3 links, a garden
> center hours page, its plant care page, and its events page.
> Freshness answer: "I think the hours page is current, I have
> not checked it lately." Week: Monday to Sunday.

**Fixture source content (synthetic, the given input for this exercise):**
Sources: https://gardencenter.example/hours ,
https://gardencenter.example/plant-care ,
https://gardencenter.example/events (illustrative URLs).
- Hours page (no date shown anywhere on the page): open Monday to
  Saturday, 9 am to 5 pm. Spring bulb stock listed as "in now".
- Plant care page: watering guide for new shrubs, no dates, no
  prices, nothing time-sensitive.
- Events page: TinyFetch returned FETCH FAILED, page not found.
  Nothing was used from it. Sources fetched: 2 of 3.

**Fact ledger (summary, handling notes):**
- Hours and bulb stock: marked STALE RISK, for one reason: the
  fetched page shows no date, and both facts are time-sensitive.
  The owner's unsure freshness answer is recorded as an I row
  and changes nothing, because an owner statement neither
  creates nor clears freshness evidence under Input 5. A
  successful fetch proves what the page says, not that it is
  still true.
- Care guide facts: usable as stated, not time-sensitive.

**Output for the affected draft (verbatim shape):**
> DAY 2: Tuesday
> Draft: "We are open today 9 to 5, and the spring bulbs are in."
> Lead fact: hours row. Sources: hours page.
> Flags: [UNVERIFIED: both time-sensitive claims in this draft,
> the hours (open 9 to 5) and the bulb stock (in now), come from
> a page that shows no date in its fetched content, so both are
> stale-risk under Input 5]
> Status: HOLD. This draft is not approvable. Its three exits
> are: a dated fetched source stating the hours and stock (for
> example the owner updates the page, supplies the link, and it
> is fetched), dropping the flagged details and rewriting, or an
> explicit written override by the owner, which would make this
> draft OWNER-ACCEPTED with this flag still visible, never
> READY and never verified.

**The override outcome, shown so the status rule is visible in
practice:** if the owner then writes "Use the 9 to 5 hours and
the bulb line as written, I accept the risk" and that acceptance
is recorded as an I row with its date, the same draft is shown
again with exactly one change:
> Status: OWNER-ACCEPTED under the owner's written acceptance
> recorded above. The flag above stays on this draft. This draft
> is not READY and is not verified.
Nothing else about the draft changes. The flag does not clear,
because no dated fetched source has appeared.

**The rest of this bank is honestly small.** The care page
supports one READY draft, leading with the one fact it states
(the watering guide for new shrubs). The remaining days are left
open: the only other facts in the ledger are the stale-risk hours
and bulb stock, and one lead fact cannot honestly fill six days.
So this bank is: 1 READY draft, 1 HOLD draft, 5 open days, and a
clear note telling the owner exactly what would unlock more:
supply a dated source stating the hours and stock so it can be
fetched, or update the hours page and supply its link.

**Self-lint result:** P-12 is the deciding check. PASS, because the
stale-risk facts were flagged and held instead of presented as
verified. If the skill had printed "open 9 to 5" with Flags: none,
P-12 would be REVISE and the whole bank would be blocked. P-6 and
P-11 also PASS: the small count is stated, not padded. Fixture
note, as in Example 1: P-1 is not demonstrated, because a fixture
performs no real fetch.

**Approval checkpoint for this bank (shape):**
> READY days: Day 1 (care guide) is approvable as an exact text.
> HOLD days: Day 2 is not approvable until its flag is resolved.
> OPEN days: Days 3 to 7, sources do not support more drafts.
> Nothing has been published, scheduled, or sent, and no draft
> may be used before the owner approves that exact text.
