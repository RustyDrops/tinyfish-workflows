# TinyFish Workflows

Two small, live-tested workflows for a real business, from Business Automation with AI Advent. Each one runs in the browser with your TinyFish API key, or you can give its workflow file to your AI agent.

Advent: Day 2 of 24. A new workflow goes live each day.

Live site: https://rustydrops.github.io/tinyfish-workflows/

Try TinyFish: https://rustydrops.github.io/tinyfish-workflows/try/

| Workflow | Live runner | Workflow file |
|---|---|---|
| Live Source Check — Fact-check a claim against live sources before you post it. Runs in about 1 minute. Saves about 60 minutes. | [Open runner](https://rustydrops.github.io/tinyfish-workflows/projects/live-source-check/) | [projects/live-source-check/workflow.md](projects/live-source-check/workflow.md) |
| Post Researcher — Build a 7-day content bank from real sources, with stale info held back instead of posted. Runs in about 3 minutes. Saves about 3 hours. | [Open runner](https://rustydrops.github.io/tinyfish-workflows/projects/post-researcher/) | [projects/post-researcher/workflow.md](projects/post-researcher/workflow.md) |

## Get a TinyFish key

A TinyFish account is needed to run the workflows: https://rustydrops.github.io/tinyfish-workflows/try/

Your API key, when you use a runner, is saved only in localStorage on your own device. It is never sent anywhere except TinyFish.

## Full packages

Days 1 and 2 each have a full, tested skill package in this repo:

- `live-source-check/` — Live Source Check, a SKILL.md skill (SKILL.md v2.2.5) that verifies prices, dates, statuses, and claims against the live web with TinyFetch and TinySearch.
- `post-researcher/` — Post Researcher: 7-Day Content Bank, a SKILL.md skill (v1.6.3) that turns 3 to 5 source links into a week of source-cited social drafts using TinyFetch first.

See `advent/README.md` for the Advent series.

Nothing here has been submitted or claimed. Author: Rusty Jordan. Licence: MIT (per-skill frontmatter).
