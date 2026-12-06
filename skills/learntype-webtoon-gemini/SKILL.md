---
name: learntype-webtoon-gemini
description: "Make a vertical-scroll webtoon with Gemini (Gemini image model for the art, Pillow for exact lettering in any script) and publish it as a draft to story.learntype.app through the LearnType MCP. Use when asked for a webtoon, comic strip or manga episode with Gemini, or to publish one to LearnType Stories."
license: MIT
compatibility: Needs Python 3 with Pillow for lettering and strips. Publishing needs the LearnType MCP server connected.
metadata:
  author: learntype
  version: "1.0"
---

# LearnType Webtoon for Gemini

Make a webtoon episode and publish it to story.learntype.app. For Gemini (Gemini CLI, Gemini app with agent skills, or any agent that runs the Gemini API).

A webtoon is read by scrolling down a phone. The site shows a story with `format: "webtoon"` as an edge-to-edge strip, lists it on the Webtoons shelf, and every picture needs alt text.

## Workflow

1. **Brief.** Ask once, with a default for each: story idea, language (bn, en, es, hi, ar, ur), reader age, episodes now, mood, cast size (keep it to 3 or fewer), content label (everyone, teen, mature). Then work without asking again.
2. **Script.** Write the episode as numbered panels: shot, what is shown, who speaks, the exact words. See `references/webtoon-craft.md`. Cover the art and read only the words: the story must survive.
3. **Look and cast.** Write one **style line** and one **character block** per character. Draw each character sheet first and look at it. Do not continue until the faces are distinct and the style is settled.
4. **Panels.** One prompt per panel: style line + character blocks + scene + camera + light + state (clothes, props, time) + "no text, no letters, no speech bubbles". Leave calm space where the balloons go. Look at every result.
5. **Lettering.** Write a balloon spec per panel and run `scripts/letter.py` so every word is exact in any script. See `references/lettering.md`.
6. **Strips.** `scripts/stack_strips.py` stacks the lettered panels into tall JPEG strips under the site limits (5 MB each, at most 60 pictures per episode).
7. **Publish as a draft** with the LearnType MCP. See `references/publishing.md`. Never make anything public without the user's explicit yes for that episode.

## Drawing with Gemini

- Use `scripts/gemini_image.py` (Gemini API, `GEMINI_API_KEY`, a free key from aistudio.google.com works within its free limits). Check Google's docs for the current image model name; the default is `gemini-2.5-flash-image`.
- **Gemini keeps a character on-model when you send it reference images.** Draw each character sheet first, then pass it with `--ref sheet.png` on every panel that character appears in, and say in the prompt what each reference is for ("the girl in the first image, same face, hair and outfit").
- If you work inside the Gemini app and not through scripts, upload the sheet to the chat and ask for one panel at a time.
- Ask for no text in the art: "no text, no letters, no speech bubbles". Lettering is added afterwards.

## Scripts

| Script | Job |
| --- | --- |
| `scripts/gemini_image.py` | Draw with the Gemini API, with reference images |
| `scripts/letter.py` | Speech balloons and captions, exact text, any script |
| `scripts/stack_strips.py` | Stack panels into strips under the story-site limits |

Example: `python3 scripts/gemini_image.py --prompt-file ... (see file) --ref sheets/mira.png --out work/p01.png`

## Rules

- Never type the words into the image prompt. Lettering is always added with `scripts/letter.py`.
- Never edit one image into the next. Redraw a flawed panel from its prompt.
- Keep one image model for the whole episode: switching shifts the look.
- Alt text describes each strip for someone who cannot see it (what happens, who speaks, in the story's language).
- Respect rights: no real people, no copyrighted characters, no living artist's name as the style.
