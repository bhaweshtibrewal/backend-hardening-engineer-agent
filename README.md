<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Backend Hardening Engineer Agent: Find out whether one click can charge twice before a customer does. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Backend Hardening Engineer: get your backend ready for paying customers

AI agent skill for any AI assistant or agent.

<h3>Find out whether one click can charge twice before a customer does.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/backend-hardening-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the invented worked example: one order sent three times with one key makes two charges, then after the repair one." width="100%"></picture></p>

</div>

**Backend Hardening Engineer Agent** is a free, open-source AI agent skill. It finds what breaks a small backend when people click twice, retry on a bad line or arrive at the same moment. It shows it with real requests against your own staging copy, then repairs it. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

**A customer taps "Pay" on a bad line and the phone tries again. Is it one charge or two?** Reading the code gives an opinion.
This sends the order three times and counts:

```text
$ python3 scripts/prove.py demo
# Pay, the key is ignored
FAIL  BH-08  one order sent three times with one key: the count moved by 3, it should move by 1
# Pay, repaired
PASS  BH-08  one order sent three times with one key: the count moved by 1, once
# The last seat, looked up first and saved after
FAIL  BH-07  10 at the same moment, 1 allowed: 10 got a yes
# The last seat, repaired
NOT SEEN  BH-07  10 at the same moment, 1 allowed: 1 got a yes
```

Shortened. The shop is invented and runs on your machine. **On your own app it uses the network and writes real records:** one
address you name, staging and test keys only. All requests wait before their last byte and go together, so they arrive closer than a loop
of curl calls. Run it inside `skills/backend-hardening-engineer-agent/`.

## What it does

<h3>More bookings than seats</h3>

<img align="right" src="assets/row-1.svg" alt="More bookings than seats: quoted from the worked example" width="470">

It sends many claims at the same moment and counts how many got in.

<br clear="all">

<h3>Leads from your own code</h3>

<img align="right" src="assets/row-2.svg" alt="Leads from your own code: a captured run" width="470">

It searches for a cache with no expiry, a lookup by id alone and a charge with no retry key. You verify each one by hand.

<br clear="all">

<h3>Twelve checks before launch</h3>

<img align="right" src="assets/row-3.svg" alt="Twelve checks before launch: a captured run" width="470">

The last line names the ones that stop the launch.

<br clear="all">

<h3>Unknown is never a pass</h3>

<img align="right" src="assets/row-4.svg" alt="Unknown is never a pass: quoted from the worked example" width="470">

A Critical or High check you did not answer leaves the review marked as not done.

<br clear="all">

**What it won't do:** who may see what or a threat model (use the [Security Architect Agent](https://github.com/bhaweshtibrewal/security-architect-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **One order sent twice.** At the same moment and once more later: one record or two.
2. **Ten claims for the last seat.** How many got in, by the answers or by your own list of records.
3. **One user in a loop.** Does the door ever say stop.
4. **The repair for each**, as one statement or one index. Then the same test again.
5. **Twelve checks before launch**: cache, keys, limits, caps, ownership, races, uploads, parsers and more. Unknown never counts as passed.
6. **Leads from your code** with file and line.
7. **Untrusted input**: slow patterns, bodies, headers and paths.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent
cd backend-hardening-engineer-agent/examples
python3 ../skills/backend-hardening-engineer-agent/scripts/checklist.py hints shop.js
python3 ../skills/backend-hardening-engineer-agent/scripts/checklist.py report answers.json | tail -2
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/backend-hardening-engineer-agent
```

Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only backend-hardening-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/backend-hardening-engineer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: where a copy runs that may be written to, which doors move money or stock and the name of the variable with a test sign-in. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

</details>

<details>
<summary><b>Example prompts</b></summary>

## Example prompts

```text
Can one tap on "Pay" charge a customer twice? Test it on my staging copy and repair it.

Run the backend hardening checklist on this repo before we launch.

Is our credits flow safe against double clicks and retried requests?

Give me a proof that two concurrent seat claims cannot both succeed, then tell me if it passed.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Backend Hardening Engineer Agent is one folder in the open Agent Skills format (`skills/backend-hardening-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/backend-hardening-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install backend-hardening-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only backend-hardening-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent
mkdir -p ~/.agents/skills && cp -R backend-hardening-engineer-agent/skills/backend-hardening-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### Does Backend Hardening Engineer Agent work with my AI assistant?

Yes. Backend Hardening Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Backend Hardening Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install backend-hardening-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/backend-hardening-engineer-agent
/plugin install backend-hardening-engineer-agent@backend-hardening-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/backend-hardening-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent
cp -R backend-hardening-engineer-agent/skills/backend-hardening-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/backend-hardening-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/backend-hardening-engineer-agent/SKILL.md
    the workflow (Agent Skills format)
skills/backend-hardening-engineer-agent/references/
    tables, templates and the worked example
skills/backend-hardening-engineer-agent/scripts/
    the scripts the skill runs
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/backend-hardening-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

<details>
<summary><b>More</b></summary>

## What the script does not see

`prove.py` sees the doors you name, one at a time. It does not see charges at the payment service, jobs that write later or a race
that needs two different doors. NOT SEEN is no proof. `checklist.py report` is only as true as the answers typed in. `hints` reads
single lines, so 0 hints is not a pass.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Backend%20Hardening%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent/edit/main/skills/backend-hardening-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`.

Backend Hardening Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
