# Webtoon and Manga Skills

Agent Skills ([agentskills.io](https://agentskills.io) format) that teach an AI assistant to make a **webtoon** (vertical scroll, color, left to right) or **manga** (pages, black and white, right to left) episode: script, character sheets, drawings, exact lettering, and a delivery pack.

| Skill | Works in | Draws with | Key needed |
| --- | --- | --- | --- |
| `webtoon-manga-gemini` | the Gemini app chat | Gemini's built-in image generation | none |
| `webtoon-manga-chatgpt` | ChatGPT chat | ChatGPT's built-in image generation | none |
| `webtoon-manga-grok` | Grok chat | Grok's built-in image generation | none |
| `webtoon-manga-claude` | Claude Code / Claude with scripts | free and open tools: Pollinations FLUX, Hugging Face, a local Stable Diffusion server | none (optional free Hugging Face token) |

The chat skills run **inside the chat app**: script, character sheet, drawings, then a delivery pack (images in order, alt texts, title, summary, format). The Claude skill also draws, letters (Pillow, any script), stacks strips and builds a PDF through scripts.

**Words in pictures:** the chat skills ask the image model to draw short balloon text and to read every letter back. If a script such as Bangla, Hindi, Arabic or Japanese comes out wrong, they redraw with empty balloons and the words are added afterwards with the optional `scripts/letter.py` (Pillow) or the Claude skill.

## Use in a chat app (no install)

Open `skills/webtoon-manga-<assistant>/paste-in-chat.md` and paste it into a Custom GPT's instructions, a Gemini Gem, a Grok project, or the first message of a chat (each is under 8,000 characters). Then say what story you want and whether it is a webtoon or manga.

## Install as a skill

```bash
npx skills add Ismail-Mirza/webtoon-manga-skills                      # all four
npx skills add Ismail-Mirza/webtoon-manga-skills --skill webtoon-manga-claude
```

Or copy a folder from `skills/` into your agent's skills directory (for example `~/.claude/skills/` or `.claude/skills/` for Claude Code, `.agents/skills/` for other agents).

## Requirements

- Gemini, ChatGPT, Grok: only the chat app with image generation.
- Claude skill, and the optional lettering script: Python 3 with Pillow (`pip install pillow`; Raqm shapes Bangla, Hindi and Arabic).

## Notes

- Each skill folder is self-contained: `SKILL.md`, `references/`, optional `scripts/`.
- The chat skills were written from what each app is documented to do and have not been run inside those apps. Test one drawing first, especially for non-Latin text.
- You must have the right to any reference pictures. Some platforms limit or require disclosure of AI-generated art: check before posting.

MIT licensed.
