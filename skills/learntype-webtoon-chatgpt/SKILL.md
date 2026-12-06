---
name: learntype-webtoon-chatgpt
description: "Make a vertical-scroll webtoon with ChatGPT image generation (one panel at a time, on-model characters, exact lettering added with Pillow) and publish it as a draft to story.learntype.app through the LearnType MCP, or hand over a publish bundle. Use when asked for a webtoon or comic episode with ChatGPT or to publish one to LearnType Stories."
license: MIT
compatibility: Needs Python 3 with Pillow for lettering and strips. Publishing needs the LearnType MCP server connected.
metadata:
  author: learntype
  version: "1.0"
---

# LearnType Webtoon for ChatGPT

Make a webtoon episode and publish it to story.learntype.app. For ChatGPT (chat with image generation, Codex, or any agent with the OpenAI image tool).

A webtoon is read by scrolling down a phone. The site shows a story with `format: "webtoon"` as an edge-to-edge strip, lists it on the Webtoons shelf, and every picture needs alt text.

## Workflow

1. **Brief.** Ask once, with a default for each: story idea, language (bn, en, es, hi, ar, ur), reader age, episodes now, mood, cast size (keep it to 3 or fewer), content label (everyone, teen, mature). Then work without asking again.
2. **Script.** Write the episode as numbered panels: shot, what is shown, who speaks, the exact words. See `references/webtoon-craft.md`. Cover the art and read only the words: the story must survive.
3. **Look and cast.** Write one **style line** and one **character block** per character. Draw each character sheet first and look at it. Do not continue until the faces are distinct and the style is settled.
4. **Panels.** One prompt per panel: style line + character blocks + scene + camera + light + state (clothes, props, time) + "no text, no letters, no speech bubbles". Leave calm space where the balloons go. Look at every result.
5. **Lettering.** Write a balloon spec per panel and run `scripts/letter.py` so every word is exact in any script. See `references/lettering.md`.
6. **Strips.** `scripts/stack_strips.py` stacks the lettered panels into tall JPEG strips under the site limits (5 MB each, at most 60 pictures per episode).
7. **Publish as a draft** with the LearnType MCP. See `references/publishing.md`. Never make anything public without the user's explicit yes for that episode.

## Drawing with ChatGPT

- Use ChatGPT's built-in image generation, one panel per request, so the art stays sharp and you can correct a single panel.
- **Keep the character on-model:** first make a character sheet (front, side, expression row), then upload or reference it in every panel prompt ("same character as the sheet: ..."). Paste the character block verbatim each time.
- ChatGPT lettering inside images breaks on long or non-Latin text (Bangla, Arabic, Hindi). Always request art with empty balloons and "no text", and add the words with `scripts/letter.py`. This needs a place to run Python: ChatGPT's code tool, Codex, or the user's machine.
- If you can only generate images (no code, no MCP), finish the panels and hand the user a **publish bundle**: panel files in order, a `panels.json` with one alt text per panel, the title, summary and language, and the exact steps in `references/publishing.md`.
- Publishing needs the LearnType MCP connected as a connector. If it is not connected, stop at the bundle and say so.

## Scripts

| Script | Job |
| --- | --- |
| `scripts/letter.py` | Speech balloons and captions, exact text, any script |
| `scripts/stack_strips.py` | Stack panels into strips under the story-site limits |

Example: `see Drawing above`

## Rules

- Never type the words into the image prompt. Lettering is always added with `scripts/letter.py`.
- Never edit one image into the next. Redraw a flawed panel from its prompt.
- Keep one image model for the whole episode: switching shifts the look.
- Alt text describes each strip for someone who cannot see it (what happens, who speaks, in the story's language).
- Respect rights: no real people, no copyrighted characters, no living artist's name as the style.
