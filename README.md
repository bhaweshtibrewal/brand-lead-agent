<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Brand Lead Agent: See which of your brand colours people cannot read and the shade that works. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Brand Lead: one clear rulebook for how your brand looks and sounds

AI brand management agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>See which of your brand colours people cannot read and the shade that works.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/brand-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of contrast_check.py on an invented brand: nine colour pairs pass, light text on amber fails and the nearest amber that passes is printed." width="100%"></picture></p>

</div>

**Brand Lead Agent** is a free, open-source AI agent skill. It keeps your brand on one page (colours, voice, pictures and the claims you can back up), checks which colours people can read, reviews every visual and plans the launch assets. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Your voice, written down</h3>

<img align="right" src="assets/row-1.svg" alt="Your voice, written down: quoted from the worked example" width="470">

A filled card shows how the brand writes, with the text before and after.

<br clear="all">

<h3>Fixes, not opinions</h3>

<img align="right" src="assets/row-2.svg" alt="Fixes, not opinions: quoted from the worked example" width="470">

Each problem names the place, the change and who makes it.

<br clear="all">

<h3>A limit on what you can claim</h3>

<img align="right" src="assets/row-3.svg" alt="A limit on what you can claim: quoted from the worked example" width="470">

Each kind of claim has a highest wording you can back up and words you never use.

<br clear="all">

<h3>The launch assets teams forget</h3>

<img align="right" src="assets/row-4.svg" alt="The launch assets teams forget: quoted from the worked example" width="470">

It lists every size to make before launch day, down to the favicon and the email signature.

<br clear="all">

**What it won't do:** making the artwork (use the [Brand Designer Agent](https://github.com/bhaweshtibrewal/brand-designer-agent)) or the product's design system (use the [Design Lead Agent](https://github.com/bhaweshtibrewal/design-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **A filled brand card.** From your site or CSS, in the shape of a complete example. Guessed lines are marked.
2. **Colours that can be read.** `contrast_check.py` checks the pairs you use and prints the nearest colour that passes.
3. **Voice in pairs.** Four switches, each with "so we write" and "not".
4. **A verdict on every visual.** `SHIP`, `FIX` with the exact change or `HOLD` with what would release it.
5. **Sizes with sources.** Covers, banners and previews from each platform's own page with the date.
6. **The launch list.** Every asset including favicons, the email signature and directory squares.
7. **The limit on claims.** The highest wording you can prove today and words you never use.
8. **A monthly check.** Home page, profiles and the last ten posts against the card.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/brand-lead-agent
cd brand-lead-agent/examples
python3 ../skills/brand-lead-agent/scripts/contrast_check.py --palette pinewick.txt --suggest --require AA
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/brand-lead-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add brand-lead -- npx -y bhaweshtibrewal-crew --only brand-lead-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/brand-lead-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. Skip any question, or say "reconfigure" later. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/brand-lead-agent/SKILL.md`, reference files that load only when a step needs them and a
   sample palette.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It gives a first result, then asks only for what is missing.
4. One small Python script (standard library, no network) that runs only when you call it. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Never change the logo, core colours or fonts without the owner's yes.
- Check contrast by calculation, not by eye.
- Never invent a customer, a quote, a number or a logo. An invented name in a picture is labelled as an example.
- A third party's name, logo or screenshot needs written consent on record.
- You prepare. The owner publishes and uploads. No paid fonts, stock or tools without a yes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Write our brand guidelines" or "make a brand reference card."
- "Brief the designer on a LinkedIn banner."
- "Review these social images before we post them."
- "We launch next week. What assets do we need?"
- "Our founder's personal posts and the company's posts look the same. Separate them."
- "Audit the brand across the site and our profiles."

## Example prompts

```text
Write our brand reference card from the site's CSS tokens, with voice and naming rules.

Check every text and background pair in palette.txt for WCAG AA.

Brief the designer on a professional network company cover and a link preview image.

We launch next week. List every asset we need, including the ones teams forget.

Audit the brand across the site and our profiles in both themes.

Write our identity card and a claim limits table, then review this launch post against it.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`contrast_check.py` does not see text over a photo or a gradient, the size a platform shows the image at and whether a colour looks
good. A complete page for an invented company is in the
[filled brand card](skills/brand-lead-agent/references/filled-brand-card.md). Copy it and change the lines.

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Brand Lead Agent is one folder in the open Agent Skills format (`skills/brand-lead-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install brand-lead-agent@bhaweshtibrewal` or copy `skills/brand-lead-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/brand-lead-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/brand-lead-agent
mkdir -p ~/.agents/skills && cp -R brand-lead-agent/skills/brand-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Brand Lead Agent?

Brand Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It keeps a brand reference card, briefs and reviews every visual, plans launch assets and audits for drift.

### Is Brand Lead Agent a Claude skill?

Yes. Brand Lead Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Brand Lead Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Brand Lead Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/brand-lead-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Brand Lead Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Brand Lead Agent installed?

Run `npx skills add bhaweshtibrewal/brand-lead-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Brand Lead Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install brand-lead-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/brand-lead-agent
/plugin install brand-lead-agent@brand-lead-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/brand-lead-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/brand-lead-agent
cp -R brand-lead-agent/skills/brand-lead-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/brand-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/brand-lead-agent/SKILL.md          the workflow (Agent Skills format)
skills/brand-lead-agent/scripts/contrast_check.py  WCAG contrast for two colours or a palette
skills/brand-lead-agent/references/       playbooks, templates and checklists the workflow loads
skills/brand-lead-agent/assets/   a sample palette with its pairs
AGENTS.md                         the same workflow for other agents
tests/                            offline tests: python3 tests/run_all.py
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/brand-lead-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/brand-lead-agent/issues/new?template=agent-got-it-wrong.yml&agent=Brand%20Lead%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/brand-lead-agent/edit/main/skills/brand-lead-agent/SKILL.md), change it and press the green button. GitHub makes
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

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Brand Lead Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
