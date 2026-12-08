# Muzli for your AI

Stop getting the same AI-made page.

AI tools design from averages, so what they make looks like everything else. With Muzli connected, your AI looks at the best real-world design before it starts, builds from it, and tells you what it took from where.

This repo holds two things: the Muzli skill, which tells your AI when and how to look at Muzli, and the settings that connect Muzli to Claude Code, Codex, Cursor and other AI tools. It is free with a Muzli account.

## Install

### Claude Code

```
/plugin marketplace add muzlix/muzli-skill
/plugin install muzli@muzli
```

Then type `/mcp`, pick muzli and sign in with your Muzli account.

### Codex

```
codex plugin marketplace add muzlix/muzli-skill
```

Then type `/plugins`, open Muzli and install it. Sign in with your Muzli account when your browser opens.

### Cursor

Add Muzli with the Add to Cursor button at https://muz.li/mcp/, then add the skill:

```
npx skills add muzlix/muzli-skill
```

### Any other tool

```
npx skills add muzlix/muzli-skill
```

Then add `https://mcp.muz.li/mcp` as a remote MCP server. Steps for Claude, ChatGPT, VS Code and the rest are at https://muz.li/mcp/.

## Try it

Ask for what you're making. You don't have to name Muzli.

- "Design a landing page for my coffee roastery that doesn't look AI-made."
- "Give me three directions for my homepage, each built on a different reference."
- "My brand colour is #0f4c5c. Find designs built around it and make me a palette."
- "Publish this and send me the link."

## What your AI does with it

1. It finds real sites like the one you asked for: shipped work from the last two years, from 200+ sources such as Awwwards, plus Muzli's collections for single sections like pricing or onboarding.
2. It picks the two or three closest and takes the one thing each is known for. It never takes a layout or a picture.
3. It builds your page from those ideas and tells you which references it used, with their links and the designers' names.
4. If you ask, it puts the result online at its own muzli.space address.

## Free and Pro

A free Muzli account gets one design a week, with everything Muzli has, and up to 5 sites online. Muzli Pro keeps Muzli on for every design. Details are at https://muz.li/mcp/.

## What's in here

| Path | What it is |
|---|---|
| `skills/muzli-design/SKILL.md` | The skill |
| `plugin.json`, `mcp.json` | The plugin for Codex, ChatGPT and Cursor, in the Agent Plugins format |
| `.claude-plugin/` | The plugin and its marketplace for Claude Code |
| `.cursor-plugin/` | Cursor's listing details |
| `.agents/plugins/` | The marketplace for Codex |
| `scripts/well_known.py` | Writes the skill index that muz.li serves at `/.well-known/agent-skills/` |

## Questions

Write to info@muz.li, or see https://muz.li/contact/.

Released under the MIT licence.
