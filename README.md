# LearnType Webtoon Skills

Agent Skills ([agentskills.io](https://agentskills.io) format) that teach an AI assistant to make a vertical-scroll **webtoon** episode and publish it as a draft to [story.learntype.app](https://story.learntype.app) through the LearnType MCP server.

| Skill | Works in | Draws with | Key needed |
| --- | --- | --- | --- |
| `learntype-webtoon-gemini` | the Gemini app chat | Gemini's built-in image generation | none |
| `learntype-webtoon-chatgpt` | ChatGPT chat | ChatGPT's built-in image generation | none |
| `learntype-webtoon-grok` | Grok chat | Grok's built-in image generation | none |
| `learntype-webtoon-claude` | Claude Code / Claude with scripts | free and open tools: Pollinations FLUX, Hugging Face, a local Stable Diffusion server | none (optional free Hugging Face token) |

The Gemini, ChatGPT and Grok skills run **inside the chat**: script, character sheet, panels, then a **publish pack** (panel order, alt texts, story card). An admin then publishes the pack from Story Studio, or an assistant with the LearnType MCP does. The Claude skill also draws, letters and publishes by itself through scripts and the MCP. Nothing goes public without an explicit yes.

**Words in pictures:** the chat skills ask the image model to draw short balloon text and make it read every letter back. If a script such as Bangla comes out wrong, they redraw with empty balloons and the words are added afterwards with the optional `scripts/letter.py` (Pillow) or the Claude skill.

## Use in a chat app (no install)

Open `skills/learntype-webtoon-<assistant>/paste-in-chat.md` and paste it into a Custom GPT's instructions, a Gemini Gem, a Grok project, or the first message of a chat (each is under 8,000 characters). Then say what story you want.

## Install as a skill

With the open skills CLI (installs into every supported agent it finds):

```bash
npx skills add <owner>/learntype-webtoon-skills                       # all four
npx skills add <owner>/learntype-webtoon-skills --skill learntype-webtoon-claude
```

Or by hand: copy a folder from `skills/` into your agent's skills directory (for example `~/.claude/skills/` or `.claude/skills/` for Claude Code, `.agents/skills/` or `~/.gemini/skills/` for Gemini CLI).

## Requirements

- Optional lettering and strips scripts: Python 3 with Pillow (`pip install pillow`; Raqm shapes Bangla, Hindi and Arabic).
- Gemini, ChatGPT, Grok: only the chat app with image generation. No keys, no Python.
- Claude skill: Python 3 with Pillow; the free image backends need no key.
- To publish: the LearnType MCP connected, with an admin account.

## Notes

- Each skill folder is self-contained: `SKILL.md`, `scripts/`, `references/`.
- The chat skills were written from what each app is documented to do and have not been run inside those apps; check how well each model renders your script's letters on one panel first.
- Panels are JPEG, PNG or WebP up to 5 MB each, at most 60 per episode; see `references/publishing.md`.

MIT licensed.
