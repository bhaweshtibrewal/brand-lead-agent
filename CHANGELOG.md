# Changelog

All notable changes to Brand Lead are listed here. Versions follow semantic versioning.

## v0.6.3

Fixes in `scripts/contrast_check.py`. Each one has a test that failed before:

- With see-through text `--suggest` could offer the background its own failing colour as the repair. It now offers only a colour for the text.
- A name that stands twice with two colours was checked with the last one only. The pair is now named as not checked.
- A second colour on the same line was dropped without a word. The line is now named as not read.
- Lines of a `--pairs` file that are no pair were dropped without a word. They are now named and the run does not pass.
- A short form of a typed flag such as `--req` lost against the saved answer. What you type wins again.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Brand Lead: one clear rulebook for how your brand looks and sounds". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.0

- Fixed: a palette line the script could not read (`#dddddd99`, `rgb(200,200,200)`) was left out without a word and the run said
  "0 of 1 pairs fail". See-through colours, rgb, hsl and oklch are read now. Any other line is listed under NOT CHECKED and the
  run ends with exit 2. If you relied on an earlier run, run it again.
- Fixed: a four-digit colour such as `#fffa` ended in a crash.
- Fixed: the LinkedIn company cover is 1512 x 256 px, the old table said 1128 x 191. Every size now has its source and date, or
  says that it is not confirmed.
- New: `references/filled-brand-card.md`, one complete card for an invented company with colours, voice pairs and five rewrites.
- New: write the pairs you use into the palette file (`muted on paper`) and only those are checked.
- New: `--suggest` prints the nearest colour that passes, for the text or for the background.
- `SKILL.md` is shorter and gives a first result before it asks.

## v0.5.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Corrected the worked example: a five-colour palette run checks 10 pairs and 6 fail AA, mostly pairs never used together. SKILL.md now says to read only the text-on-background pairs.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `brand-lead-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
