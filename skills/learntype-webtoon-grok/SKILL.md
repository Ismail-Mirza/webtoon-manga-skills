---
name: learntype-webtoon-grok
description: "Make a vertical-scroll webtoon with Grok image generation (xAI) and exact Pillow lettering in any script, then publish it as a draft to story.learntype.app through the LearnType MCP. Use when asked for a webtoon or comic episode with Grok or xAI, or to publish one to LearnType Stories."
license: MIT
compatibility: Needs Python 3 with Pillow for lettering and strips. Publishing needs the LearnType MCP server connected.
metadata:
  author: learntype
  version: "1.0"
---

# LearnType Webtoon for Grok

Make a webtoon episode and publish it to story.learntype.app. For Grok (Grok app, the xAI API, or any agent that runs the xAI image API).

A webtoon is read by scrolling down a phone. The site shows a story with `format: "webtoon"` as an edge-to-edge strip, lists it on the Webtoons shelf, and every picture needs alt text.

## Workflow

1. **Brief.** Ask once, with a default for each: story idea, language (bn, en, es, hi, ar, ur), reader age, episodes now, mood, cast size (keep it to 3 or fewer), content label (everyone, teen, mature). Then work without asking again.
2. **Script.** Write the episode as numbered panels: shot, what is shown, who speaks, the exact words. See `references/webtoon-craft.md`. Cover the art and read only the words: the story must survive.
3. **Look and cast.** Write one **style line** and one **character block** per character. Draw each character sheet first and look at it. Do not continue until the faces are distinct and the style is settled.
4. **Panels.** One prompt per panel: style line + character blocks + scene + camera + light + state (clothes, props, time) + "no text, no letters, no speech bubbles". Leave calm space where the balloons go. Look at every result.
5. **Lettering.** Write a balloon spec per panel and run `scripts/letter.py` so every word is exact in any script. See `references/lettering.md`.
6. **Strips.** `scripts/stack_strips.py` stacks the lettered panels into tall JPEG strips under the site limits (5 MB each, at most 60 pictures per episode).
7. **Publish as a draft** with the LearnType MCP. See `references/publishing.md`. Never make anything public without the user's explicit yes for that episode.

## Drawing with Grok

- Use `scripts/grok_image.py` (xAI image API, `XAI_API_KEY`). Check xAI's docs for the current image model; the default is `grok-2-image`. In the Grok app, generate one panel per request.
- The image API is text to image, so identity is held with a fixed **character block** (40 to 70 words: age, face, hair, outfit, colors, one distinctive mark) pasted verbatim into every panel prompt, plus one style line. Keep the cast small with strong silhouettes and colors. If the current API accepts reference images, use the character sheet as a reference too.
- Generate 2 to 3 options per panel (`--n 3`) and keep the best.
- Ask for no text in the art: "no text, no letters, no speech bubbles". Lettering is added afterwards.

## Scripts

| Script | Job |
| --- | --- |
| `scripts/grok_image.py` | Draw with the xAI image API |
| `scripts/letter.py` | Speech balloons and captions, exact text, any script |
| `scripts/stack_strips.py` | Stack panels into strips under the story-site limits |

Example: `python3 scripts/grok_image.py --prompt "$(cat p01.txt)" --out work/p01.png --n 3`

## Rules

- Never type the words into the image prompt. Lettering is always added with `scripts/letter.py`.
- Never edit one image into the next. Redraw a flawed panel from its prompt.
- Keep one image model for the whole episode: switching shifts the look.
- Alt text describes each strip for someone who cannot see it (what happens, who speaks, in the story's language).
- Respect rights: no real people, no copyrighted characters, no living artist's name as the style.
