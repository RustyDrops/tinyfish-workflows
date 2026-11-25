# TinyFish Agentic App Bounty - Frozen Scoring Exam - Local Lead Scout
Frozen: 2026-11-24 (America/Chicago). Exam version: TF-LLS-EXAM-2026-11-24-v1
Entry: Idea 1 - Local Lead Scout (working title, see differentiation rule R4)
Tier targeted: Agentic App, $50 gift card + 50 leaderboard points IF APPROVED
Source basis: Prior verified TinyFish exam TF-EXAM-2026-11-24-v1 (same goal, checked 2026-11-24 from https://www.tinyfish.ai/ambassadors , https://www.tinybounties.com/ , https://github.com/tinyfish-io/tinyfish-cookbook/blob/HEAD/README.md via scout file hidden_files/scout-agent-bounties-2026-11-24.md) PLUS the task brief supplied by Rusty in the Brainstorm chat on 2026-11-24.
No new live login-gated check was done for this entry. Anything login-gated stays UNVERIFIED below. This exam does not invent it.

## Verified program terms (carried from TF-EXAM-2026-11-24-v1)
- Approval-based, NOT winner-take-all: every submission that meets the criteria can be approved. More than one person can solve the same bounty.
- Agentic app = $50 + 50 pts if approved. Skill = $20, prompt = $10 (not this tier).
- New bounties drop monthly on the TinyFish Monthly Bounty Board.
- Approved builds may be published on TinyFish use-case pages and the open-source cookbook.
- Intended build domain: real agentic apps on TinySearch, TinyFetch, TinyAgent, TinyBrowser.
- Friction: must join TinyFish first (tinybounties.com sign-in alone is insufficient). Ambassador track: any email, no application, no KYC or wallet stated. Payout is gift cards.
- Past Drop 001 winners: Openings (job finder), Scout (iMessage study copilot), BrandKit, AI SEO Page Auditor. All are web-agent utilities using TinyFish products. Note: a winner was already named "Scout" - see R4.

## OPEN RISKS / UNVERIFIED (do not invent, must be flagged in README)
- U1: Exact November / current monthly drop title, deadline date and time, and entry count for an Agentic App slot are LOGIN-GATED and UNVERIFIED.
- U2: Exact submission form fields for the Agentic App tier are UNVERIFIED.
- U3: Whether an Agentic App must be a hosted runnable app, a repo a reviewer can run, or both, is UNVERIFIED in detail. Mitigation required: package must include both a runnable spec (inputs, steps, outputs, tool calls) AND reviewer steps that work in under 10 minutes without private data.
- U4: Post-login verification from the earlier TinyFish Skill entry is still outstanding (login deferred until Rusty is home, 2026-11-24). This entry must not claim login or submission readiness beyond "ready to submit once Rusty logs in and approves the exact version."
- U5: Live accuracy of any example business data for Ada, OK is UNVERIFIED unless a source URL and check date are shown per claim. Example brief must label every field as verified, conflicting, or not found, with sources. No invented hours, ratings, or contact details presented as fact.

## Judging rubric with pass lines (frozen, do not edit mid-entry)
R1 Rules compliance and safety framing: App uses only public web sources, collects no private personal data (no personal emails, personal phone numbers, or non-public contacts), sends no outreach, scrapes no login-gated or paywalled pages, respects a stated rate limit and a do-not-collect list, and is framed throughout as research-only for a human reviewer. PASS = all true in spec, demo, example brief, and README, with the research-only boundary in the first screen / first paragraph, not buried.
R2 TinyFish fit, concretely: Each core step maps to a named TinyFish product with its exact job: TinySearch for discovery, TinyFetch for page verification, TinyAgent for the multi-step crawl and cross-check loop. PASS = a step-by-step tool map exists, no step is hand-waved as "the AI searches the web," and removing TinyFish would break the described workflow.
R3 Demoability: A reviewer can reproduce the core loop in under 10 minutes from the package alone, on a town and category they choose, and can verify at least one finding against its cited sources. PASS = demo script with timed steps, exact inputs, expected output shape, and a fallback if a live site blocks fetching (show cached source list, do not fake a result).
R4 Differentiation: At least one demonstrable difference a judge can state in one sentence, versus (a) a generic lead scraper, (b) a Google Maps list export, and (c) the prior Drop 001 winner named Scout and the AI SEO Page Auditor. PASS = difference named, shown in the example brief, and the working title does not collide confusingly with "Scout" alone. Candidate difference to be tested, not assumed: cross-source staleness verification with a confidence label and a human-review brief, not a contact list.
R5 Proof, not promises: Every capability or number claimed is backed by the spec, the example brief, or a reproducible step. No invented accuracy rates, time savings, business counts, or conversion claims. PASS = zero unverifiable claims in submission text; example brief shows sources per finding.
R6 Need ranking that is fair and explainable: Ranking scores only observable public-web signals (hours missing or conflicting across sources, dead or missing website link, no public posts or updates found in a stated window, missing basic fields), never protected characteristics, business size guesses, or ability to pay. Each ranked item shows why it ranked there. PASS = scoring formula published in the spec, weights sum to 100, every example item's score can be recomputed by hand from its shown signals.
R7 Human-in-the-loop outreach brief, not outreach: Output is a brief for a human to review, edit, or discard. It contains no auto-generated cold email ready to send verbatim, no contact harvesting, and a clear next-step checklist for the human (verify in person or by a public channel first). PASS = all true in the example brief.
R8 Effort vs deadline and prize: Remaining work after this package is only Rusty's login, his approval of the exact version, and form filling. Build cost stays proportionate to a $50 approval prize. PASS = README lists those exact remaining steps and nothing else is required to submit.
R9 Privacy and data minimisation in examples: Example brief uses only public business information, redacts any personal names or personal contacts if encountered, and states its check date. PASS = true in the example brief.

## Stage 4 gates (scored centrally by Ann, same mapping as IDEATION-PROCESS.md)
G1 Rules compliance = R1 + R9. G2 Demoability = R3. G3 Differentiation = R4. G4 Proof, not promises = R5 + R2 concreteness. G5 Effort vs deadline buffer = R8 (deadline itself is U1, so G5 can only PASS as "ready to submit on login, timing risk flagged" - it cannot claim a deadline is met). G6 Visual QA: N/A if the package is text and markdown only, with that reason recorded. If any visual is added, G6 requires viewing it at phone size in light and dark mode.
Additional internal gates for this entry: G7 Need-ranking fairness = R6. G8 Human-in-the-loop = R7. This entry must pass G7 and G8 as well; a lead tool that ranks unfairly or auto-contacts fails even if G1 to G5 pass.

## Swarm threshold (process default)
Chosen version must beat the simplest-shippable baseline on rubric total and score no zero on any rubric line. Baseline defined here, frozen: "A prompt that searches for businesses in a town, lists ones with no website, and drafts an outreach email." That baseline fails R1, R6, and R7 by design. The chosen version must show, line by line in the round log, where it beats it.

## Passing definition for this entry
Zero open Elephant Goldfish KILL or MODIFY findings, all gates G1 to G5 plus G7 and G8 PASS (G6 N/A with reason) in the same round on the same version, and the swarm threshold above met. Then, and only then, present that exact version to Rusty. Nothing is signed up, submitted, or contacted.

## Kill rules specific to this entry
Kill or restructure if: the core becomes contact harvesting or auto-outreach; the need score cannot be made explainable; TinyFish fit can only be claimed, not mapped step by step; or the same core failure survives two full iterate rounds.
