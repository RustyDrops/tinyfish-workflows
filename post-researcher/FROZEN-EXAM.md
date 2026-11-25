# Frozen Exam: TinyFish Idea 3, Post Researcher: 7-Day Content Bank

Frozen: 2026-11-24 (America/Chicago)
Exam version: v1.0, frozen before any drafting. Do not edit to make a draft pass.
Source basis: Rusty's task brief in this chat (2026-11-24) plus the scouted
TinyFish facts already recorded for the At-a-Glance package on 2026-11-24.
Live Bounty Board rules are login-gated and UNVERIFIED. That limitation is
recorded here, not hidden. Any claim below marked scout-reported must be
re-verified on the live board before submission.

## Official / scout-reported facts

- Platform: TinyFish monthly Bounty Board, approval-based, more than one
  person can win the same bounty.
- Tier for this entry: Skill. Payout scout-reported: $20 gift card if approved.
  Apps $50, prompts $10 (not this entry).
- TinyFish products named in the brief: TinySearch, TinyFetch, TinyAgent.
  This skill must teach a TinyFetch-first workflow, not a generic workflow
  that happens to mention TinyFish once.
- Submission deliverables for this package (per Rusty's task):
  standalone SKILL.md, examples.md with at least 3 prompt/output examples,
  submission description, README with submission steps.
- Friction: Ambassador sign-up and board sign-in are Rusty-only steps.
  Nothing is signed up, submitted, or posted in this process.
- Deadline: monthly drops change. No fixed date is claimed. README must
  tell Rusty to re-check the current drop is open before submitting.

## Judging criteria turned into pass lines

C1 TinyFish specificity: The workflow cannot run as written without
   TinyFetch (or a named TinyFish fetch step). Removing the word TinyFish
   must break the instructions. PASS line: at least 3 steps explicitly
   require TinyFetch behavior (fetch the source page itself, extract from
   fetched content only, re-fetch to verify a conflict) and the skill
   states what to do when TinyFetch fails or returns partial content.
C2 No invented facts: Every factual claim in every draft must trace to a
   fetched source line. PASS line: skill includes a fact ledger format
   (claim, source URL, exact supporting text or paraphrase boundary),
   a rule that search snippets are never a source, and a conflict rule
   (if two fetched pages disagree, use only what both agree on or flag it).
C3 No fake testimonials or social proof: PASS line: explicit ban on
   invented testimonials, reviews, customer counts, results, and quotes,
   with a placeholder rule ([OWNER TO SUPPLY: real quote] or omit).
C4 Approval gate: PASS line: drafts only by default, nothing is published,
   scheduled, or sent without the owner approving the exact final text of
   each post. Approval of one version does not approve an edited version.
   The output format ends in a clear approval checkpoint, not a publish step.
C5 7-day bank completeness: Input is 3 to 5 source links. Output is 7
   drafts (one per day) OR a smaller honest bank when sources support
   fewer, with the shortfall stated plainly and no padding with invented
   material. PASS line: skill never pads to 7 with unsupported posts.
C6 Brand voice without invention: Drafts may use an owner-supplied voice
   note (tone words, banned words, example post). PASS line: if no voice
   note is supplied, skill asks for one or uses a neutral plain voice and
   says so. It must not invent brand history, prices, dates, or offers.
C7 Unverified flagging: Anything not verified on a fetched page gets a
   visible flag in the output: [UNVERIFIED: reason]. PASS line: flags
   appear in the worked examples, not only in the rules.
C8 Self-contained and safe: No API keys, no accounts, no external
   scheduler, no posting connector required to use the skill. No personal
   data, no local file paths, no em-dashes in any package file.
C9 Testability: A reviewer can run the skill in under 15 minutes with
   3 public links and check the output against a numbered self-lint.
   PASS line: self-lint has at least 8 checkable items with IDs, and at
   least one worked example shows a REVISE / blocked output, not only wins.
C10 Examples quality: At least 3 prompt/output examples in examples.md,
    covering: (a) a clean 7-day bank from sufficient sources, (b) a thin
    source set where the bank is honestly smaller or flagged, (c) a
    conflict or unverified case where a claim is dropped or flagged.
    Each example shows the fact ledger or its summary, not only captions.

## Frozen gates (Stage 4, scored centrally by Ann)

G1 Rules compliance: tier, deliverables, no signup/submission, no
   personal data, no em-dashes, license and attribution honest.
G2 Demoability: a judge with TinyAgent and 3 public links can follow
   SKILL.md alone and produce the bank format shown in examples.md.
G3 Differentiation: one sentence a judge can repeat: this is the content
   skill that refuses to invent facts, testimonials, or approval, and
   proves it with a fact ledger and a blocked example. If the package
   reads as a generic content calendar, G3 fails.
G4 Proof not promises: no measured claims unless measured. No claim of
   time saved, engagement lift, or accuracy percentage without evidence.
   Illustrative examples must be labeled illustrative.
G5 Effort vs deadline: package is complete in this folder, no external
   dependency blocks Rusty's review. Monthly drop timing is flagged,
   not assumed.
G6 Visual QA: not applicable, this is a text skill with no visuals.
   Recorded as N/A with reason, not claimed as passed by viewing.

## Swarm threshold

Chosen version must beat a simplest-shippable baseline (a one-page
prompt that drafts 7 posts from links with no ledger, no gate, no flags)
on C1 to C10 total, with no criterion scoring zero.

## Kill rules (from IDEATION-PROCESS.md)

Kill if: rules conflict with no pivot, core claim unverifiable, entry
needs unapproved signup/money, reused asset does not transfer to a
standalone TinyFish skill, or the same core failure survives 2 rounds.

## Reuse inventory

- Source asset: Rusty's post-researcher-maker-scheduler skill
  (~/workspace/custom-skills/post-researcher-maker-scheduler/), proven
  in a real STEMpact weekly run. Reused: verify-on-source-page rule,
  conflict rule, approval gate, three-question check.
- NOT reused: Facebook Page connector scheduling, Pillow graphics,
  local file paths, Page-specific instructions. The TinyFish version
  stops at a reviewed draft bank. Scheduling and graphics are out of
  scope and must be stated as out of scope.
- SocialForge rules reused: drafts only, QA gate, approval per exact
  version, testimonials never fake.
- Explicitly NOT reused: At-a-Glance Updates skill (separate entry v1.3.2).
