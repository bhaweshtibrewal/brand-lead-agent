<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Brand Lead Agent: See which of your brand colours people cannot read and the shade that works. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Brand Lead: one clear rulebook for how your brand looks and sounds

AI brand management agent: an AI agent skill for any AI assistant or agent.

<h3>See which of your brand colours people cannot read and the shade that works.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/brand-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of contrast_check.py on an invented brand: nine colour pairs pass, light text on amber fails and the nearest amber that passes is printed." width="100%"></picture></p>

</div>

**Brand Lead Agent** is a free, open-source AI agent skill. It keeps your brand on one page (colours, voice, pictures and the claims you can back up), checks which colours people can read, reviews every visual and plans the launch assets. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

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

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only brand-lead-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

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
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Brand Lead Agent is one folder in the open Agent Skills format (`skills/brand-lead-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/brand-lead-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install brand-lead-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/brand-lead-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only brand-lead-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/brand-lead-agent
mkdir -p ~/.agents/skills && cp -R brand-lead-agent/skills/brand-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Brand Lead Agent?

Brand Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It keeps a brand reference card, briefs and reviews every visual, plans launch assets and audits for drift.

### Does Brand Lead Agent work with my AI assistant?

Yes. Brand Lead Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Brand Lead Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Brand Lead Agent installed?

Run `npx skills add bhaweshtibrewal/brand-lead-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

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
cp -R brand-lead-agent/skills/brand-lead-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/brand-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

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
