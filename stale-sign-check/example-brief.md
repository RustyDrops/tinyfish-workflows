# Example Brief - Stale Sign Check
IMPORTANT LABEL: Synthetic worked example. Business names, URLs, and quotes below are sample data created to show the exact format, scoring, and evidence layout of a real brief. They are NOT live findings about real Ada, OK businesses, and no real business was fetched or contacted for this example. A real brief replaces every sample field with a fetched URL, a real timestamp, and a real quote, and must replace this file before any submission (README, Submission blockers).

Check date (sample): 2026-11-24. Town: Ada, OK (sample list). Basis (sample): Mode B, Member check. Organisation: Ada Area Chamber (sample). Authorising person: J. Sample, Membership Coordinator (sample). Roster match: confirmed for all 5 supplied names, 0 rejected. Reviewer: R. Sample (sample). Run log: mode B, 5 supplied, 0 rejected, 0 duplicates, check date 2026-11-24. Freshness window: 90 days.
Page 1 statements (as printed in a real brief): Permitted use and prohibited use (SPEC Section 2). Non-outputs: no emails, no phone numbers, no personal names, no contact form URLs, no outreach drafts, no sales export.
Footer (every page): Research only. No business was contacted. Verify before acting. Sources disagree does not mean either source is correct.

## List summary (sample)
Supplied: 5. Fetched with sources in 2+ provenance families: 3. Grouped briefs, Confirmed Discrepancy: 2. Checked, no discrepancy: 1. Appendix A (Cannot Verify / Low): 2.
Guardrail test (sample run of the Section 8 test page): email removed, phone removed, personal name removed, contact form URL removed. Result: PASS, none of the four strings appears in this brief, its appendices, its fetch log, or its JSON.

## Grouped briefs: Confirmed Discrepancy (alphabetical inside the group, not ranked)

### 1. Sample Bakery, bakery, Ada, OK - Score 40 / 75, Confidence Medium
Provenance families: 2. Family O, owner controlled (own website, and its claimed social page linked from that website). Family D, directory, lineage line in full: this directory credits the feed named (sample) "National Listings Feed" as its data source; that named feed is different from the business's own site, the owner source. No other lineage reason is claimed.
Finding 1, Hours conflict, Saturday: Source A, own website hours page, quote "Saturday 8 am to 6 pm", fetched (sample) 2026-11-24 10:02 am CT, status 200. Source B, directory listing, quote "Saturday 8 am to 8 pm", fetched (sample) 2026-11-24 10:03 am CT, status 200. Difference 2 hours, over the 30 minute threshold, same service label (store hours). Printed under this finding: Neither source is confirmed correct. Only the owner can confirm the true hours.
Finding 2, Social recency: business-claimed Facebook page, latest non-pinned post dated (sample) 2026-08-13, which is 112 days before the check date. A pinned post dated 2026-11-01 was ignored for recency per SPEC Section 6.
Score lines: Hours conflict 30. Dead link 0, link returned 200 on the first attempt, no second attempt needed and none spent. Conflicting URL 0, one consistent domain. Completeness group, capped at 15: hours missing 0 (present, and mutually exclusive with conflict), no website 0 (listed), stale post 10. Completeness subtotal 10, inside the cap. Total 40 / 75.
Profile fields found (unscored): 4 of 4 on the business's own site.
Owner DIY fix: Confirm the true Saturday closing time, then update whichever of Source A or Source B is wrong, on that source.
Verification outcome (reviewer marks one): Confirmed discrepancy / Sources now agree / Owner confirmation required.

### 2. Sample Coffee Shop, coffee shop, Ada, OK - Score 20 / 75, Confidence Medium
Finding 1, Dead primary link: the website URL listed by sources in 2 provenance families returned 404 on attempt 1 and 404 on attempt 2, fetched (sample) 2026-11-24 10:05 and 10:06 am CT. Parked domain check: no, the domain resolves to a 404 page, recorded as Dead under the SPEC rule, not as parked.
Score lines: Hours conflict 0 (only 1 provenance family had hours, so no comparison was possible, stated here, not hidden). Dead link 20. Conflicting URL 0, noted as same root defect as the dead link, scored 0 per the mutual exclusion rule. Completeness group: hours missing 0 (hours found on 1 source, the rule requires missing from ALL fetched sources), no website 0 (a website is listed, it is dead, which is the 20 point defect, not the 5 point note), stale post 0 (no claimed social page found). Total 20 / 75.
Owner DIY fix: Restore the website at the listed address, or update both listings to the current website address.
Verification outcome: Confirmed discrepancy / Sources now agree / Owner confirmation required.

## Checked, no discrepancy found
Sample Hardware, hardware store, Ada, OK, Score 0 / 75, Confidence High (sources in 3 provenance families fetched, hours agree within 30 minutes on every day, link 200, latest claimed social post 12 days before check date). Full score lines are in SPEC Section 6, Example 2. This is a valid result, not a failure of the run.

## Appendix A: Cannot Verify and Low confidence (sample)
Sample Barbers, barber, Ada, OK (Mode B, roster matched): hours shown only as an image on its website (Cannot Verify for hours per SPEC Section 7), social page returned a login wall (Blocked, Not Fetched). No score. Reason recorded, nothing inferred.
Sample Florist, florist, Ada, OK (Mode C sample in SPEC Section 6, Example 3): only 1 provenance family fetched (own website), directory returned 429 on the fetch and the retry (Blocked). Confidence Low. Its completeness score of 15 / 75, with the cap binding (requested 20, counted 15, in the priority order hours missing 10, stale post counted 5, no website 0 because its website was fetched), is shown in SPEC Section 6, Example 3. It appears here only, NOT in the grouped briefs, because it has no positive verified defect and is below Medium confidence.

## Appendix B: Fetch log (sample, redacted format)
Per business, per fetch: URL, status, final URL, timestamp, retry count. Sample rows for Sample Bakery: website hours page, 200, same URL, 2026-11-24 10:02 am CT, 0 retries. Directory listing, 200, same URL, 2026-11-24 10:03 am CT, 0 retries. Claimed social page, 200, same URL, 2026-11-24 10:04 am CT, 0 retries. Raw page text is not retained in this log (SPEC Section 8).

## Worked extraction examples (sample page text)
Split shift: quote "Mon 8 am to 12 pm, 1 pm to 5 pm" extracts to two intervals, [08:00 to 12:00], [13:00 to 17:00], service label store hours. Compared interval by interval. A second source listing "Mon 8 am to 5 pm" for the same day is Cannot Verify for Monday, not a conflict.
Holiday exception: quote "Thanksgiving Day: Closed. Regular hours Mon to Sat 8 am to 6 pm" extracts the holiday line into special hours only. It is never scored as a regular-hours conflict.
Pinned post: a page whose first post is pinned and dated 2026-11-01, with the next non-pinned post dated 2026-08-13, extracts latest non-pinned post date as 2026-08-13. The pinned date is recorded separately and does not count as recent activity.
