# TinyFish Workflows

Four small, live-tested workflows for a real business, from Business Automation with AI Advent. Each one runs in the browser with your TinyFish API key, or you can give its workflow file to your AI agent.

Live site: https://rustydrops.github.io/tinyfish-workflows/

| Workflow | Live runner | Workflow file |
|---|---|---|
| Live Source Check — Fact-check a claim against live sources before you post it. About 10 minutes. | [Open runner](https://rustydrops.github.io/tinyfish-workflows/projects/live-source-check/) | [projects/live-source-check/workflow.md](projects/live-source-check/workflow.md) |
| Post Researcher — Build a 7-day content bank from real sources, with stale info held back instead of posted. About 30 minutes to review. | [Open runner](https://rustydrops.github.io/tinyfish-workflows/projects/post-researcher/) | [projects/post-researcher/workflow.md](projects/post-researcher/workflow.md) |
| Stale Sign Check — Scan everywhere your business is listed, compare each listing against your source of truth, and flag anything that does not match. About 15 minutes. | [Open runner](https://rustydrops.github.io/tinyfish-workflows/projects/stale-sign-check/) | [projects/stale-sign-check/workflow.md](projects/stale-sign-check/workflow.md) |
| Weekly Web Sweep — Days 1 to 3 on one weekly loop, so your web presence mostly watches itself. About an hour a week. | [Open runner](https://rustydrops.github.io/tinyfish-workflows/projects/weekly-web-sweep/) | [projects/weekly-web-sweep/workflow.md](projects/weekly-web-sweep/workflow.md) |

## Get a TinyFish key

A TinyFish account is needed to run the workflows: https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTGllbklLVk8yM2VEUklXUmhiSk9NRUpiMWg.OgsHiKSV3AOVGyDygAlpGInf0CMZRYWo3eF-JbK4DWc

Your API key, when you use a runner, is saved only in localStorage on your own device. It is never sent anywhere except TinyFish.

## Full packages

Days 1 to 3 each have a full, tested skill package in this repo:

- `live-source-check/` — Live Source Check, a SKILL.md skill (SKILL.md v2.2.5) that verifies prices, dates, statuses, and claims against the live web with TinyFetch and TinySearch.
- `post-researcher/` — Post Researcher: 7-Day Content Bank, a SKILL.md skill (v1.6.3) that turns 3 to 5 source links into a week of source-cited social drafts using TinyFetch first.
- `stale-sign-check/` — Stale Sign Check, an agentic app package (SPEC v32 + runnable build) that checks whether a business's own public sources agree with each other, using TinySearch and TinyFetch.

Day 4 is a scheduling routine built on the first three, so it has no separate package. See `advent/README.md` for the Advent series.

Nothing here has been submitted or claimed. Author: Rusty Jordan. Licence: MIT (per-skill frontmatter).
