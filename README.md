# LearnType Webtoon Skills

Agent Skills ([agentskills.io](https://agentskills.io) format) that teach an AI assistant to make a vertical-scroll **webtoon** episode and publish it as a draft to [story.learntype.app](https://story.learntype.app) through the LearnType MCP server.

| Skill | For | Draws with |
| --- | --- | --- |
| `learntype-webtoon-claude` | Claude | free and open tools: Pollinations FLUX, Hugging Face, a local Stable Diffusion server |
| `learntype-webtoon-gemini` | Gemini | the Gemini image model, with reference images for on-model characters |
| `learntype-webtoon-chatgpt` | ChatGPT | ChatGPT image generation |
| `learntype-webtoon-grok` | Grok | the xAI image API |

All four share one workflow: brief, script, style and cast, panels, exact lettering with Pillow (Bangla, Hindi, Arabic and any script), strips under the site's limits, then a draft on the site. Nothing goes public without an explicit yes.

## Install

With the open skills CLI (installs into every supported agent it finds):

```bash
npx skills add <owner>/learntype-webtoon-skills                       # all four
npx skills add <owner>/learntype-webtoon-skills --skill learntype-webtoon-claude
```

Or by hand: copy a folder from `skills/` into your agent's skills directory (for example `~/.claude/skills/` or `.claude/skills/` for Claude Code, `.agents/skills/` or `~/.gemini/skills/` for Gemini CLI).

## Requirements

- Python 3 with Pillow (`pip install pillow`) for lettering and strips; Raqm support for Bangla, Hindi and Arabic shaping (included in standard Pillow wheels).
- An image source: nothing for Claude's free default, `GEMINI_API_KEY` for Gemini, `XAI_API_KEY` for Grok, none for ChatGPT's built-in image tool.
- To publish: the LearnType MCP connected, with an admin account.

## Notes

- Each skill folder is self-contained: `SKILL.md`, `scripts/`, `references/`.
- The Gemini and Grok scripts call those APIs directly and are untested against the live services. Model names change: check the provider's current docs and pass `--model`.
- Panels must reach the MCP as https links (JPEG, PNG or WebP up to 5 MB, at most 60 per episode); see `references/publishing.md`.

MIT licensed.
