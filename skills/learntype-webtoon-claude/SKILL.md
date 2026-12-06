---
name: learntype-webtoon-claude
description: "Make a vertical-scroll webtoon with Claude driving free or open-source image tools (Pollinations FLUX, Hugging Face, local Stable Diffusion) and exact Pillow lettering in any script, then publish it as a draft to story.learntype.app through the LearnType MCP. Use when asked for a webtoon, comic or manga episode, or to publish one to LearnType Stories."
license: MIT
compatibility: Needs Python 3 with Pillow for lettering and strips. Publishing needs the LearnType MCP server connected.
metadata:
  author: learntype
  version: "1.0"
---

# LearnType Webtoon for Claude

Make a webtoon episode and publish it to story.learntype.app. For Claude (Claude Code, Claude Desktop with skills, or any Claude agent that can run scripts).

A webtoon is read by scrolling down a phone. The site shows a story with `format: "webtoon"` as an edge-to-edge strip, lists it on the Webtoons shelf, and every picture needs alt text.

## Workflow

1. **Brief.** Ask once, with a default for each: story idea, language (bn, en, es, hi, ar, ur), reader age, episodes now, mood, cast size (keep it to 3 or fewer), content label (everyone, teen, mature). Then work without asking again.
2. **Script.** Write the episode as numbered panels: shot, what is shown, who speaks, the exact words. See `references/webtoon-craft.md`. Cover the art and read only the words: the story must survive.
3. **Look and cast.** Write one **style line** and one **character block** per character. Draw each character sheet first and look at it. Do not continue until the faces are distinct and the style is settled.
4. **Panels.** One prompt per panel: style line + character blocks + scene + camera + light + state (clothes, props, time) + "no text, no letters, no speech bubbles". Leave calm space where the balloons go. Look at every result.
5. **Lettering.** Write a balloon spec per panel and run `scripts/letter.py` so every word is exact in any script. See `references/lettering.md`.
6. **Strips.** `scripts/stack_strips.py` stacks the lettered panels into tall JPEG strips under the site limits (5 MB each, at most 60 pictures per episode).
7. **Publish as a draft** with the LearnType MCP. See `references/publishing.md`. Never make anything public without the user's explicit yes for that episode.

## Drawing with Claude

Claude does not draw pixels itself, so it drives an image tool and judges the result by looking at it.

- `scripts/gen_image.py` is the free default: backend `pollinations` (hosted FLUX, no key, rate limited, one request at a time), `hf` (free Hugging Face token in `HF_TOKEN`), or `a1111` (a local Forge/A1111/SD.Next server, best for consistency with a LoRA). The free hosted backends take no reference images, so identity is held with a fixed **character block** pasted into every prompt, the same style line and nearby seeds.
- If the session has a better image tool (an image MCP server, or the user's own API key), use it and keep the rest of the workflow.
- **View every image** with the file-read tool before lettering: faces, hands, extra fingers, stray text, panel mood. Redraw by replacing the guilty clause of the prompt, never by piling on corrections. Keep the seed `.json` written beside each image.
- Ask for no text in the art. Lettering is added afterwards.

## Scripts

| Script | Job |
| --- | --- |
| `scripts/gen_image.py` | Draw with free backends (Pollinations, Hugging Face, local A1111) |
| `scripts/letter.py` | Speech balloons and captions, exact text, any script |
| `scripts/stack_strips.py` | Stack panels into strips under the story-site limits |

Example: `python3 scripts/gen_image.py --prompt-file p01.txt --out work/p01.png --width 768 --height 1024 --count 3`

## Rules

- Never type the words into the image prompt. Lettering is always added with `scripts/letter.py`.
- Never edit one image into the next. Redraw a flawed panel from its prompt.
- Keep one image model for the whole episode: switching shifts the look.
- Alt text describes each strip for someone who cannot see it (what happens, who speaks, in the story's language).
- Respect rights: no real people, no copyrighted characters, no living artist's name as the style.
