---
name: learntype-webtoon-chatgpt
description: "Make a vertical-scroll webtoon episode inside ChatGPT chat, with no API key and no setup: script, character sheet, panels with ChatGPT's built-in image generation, and a ready-to-publish pack for story.learntype.app. Use when asked for a webtoon, comic strip or manga episode in ChatGPT, or to prepare one for LearnType Stories."
license: MIT
compatibility: Works in ChatGPT (chatgpt.com or the app) using its built-in image generation. No API key. Publishing to story.learntype.app is done from the pack by an admin (Story Studio) or an assistant with the LearnType MCP.
metadata:
  author: learntype
  version: "1.1"
---

# LearnType Webtoon for ChatGPT

Make a webtoon episode entirely in ChatGPT (chatgpt.com or the app), with ChatGPT's built-in image generation. At the end you give the user a **publish pack** that goes to story.learntype.app as a draft.

A webtoon is read by scrolling down a phone: tall panels, one after another, no gaps. Work in this order and do not skip ahead.

## 1. Brief (ask once)

Ask in one message, with a default for each, then work without asking again: story idea, language (bn, en, es, hi, ar, ur), reader (default teen), mood, cast size (max 3), number of panels (default 24), content label (everyone, teen, mature). If the user has no idea, offer three one-line stories.

## 2. Script

Number every panel: shot, what is shown, who speaks, the exact words (see `references/webtoon-craft.md`). Dialogue is short: at most 8 words a balloon, 2 balloons a panel. Read the words alone: the story must still make sense. Show the script and wait for a yes or changes before drawing.

## 3. Style line and character sheets

Write one **style line** (for example "clean line art, flat soft colors, warm light, simple backgrounds") and one **character block** per character. Draw each character sheet first, look at it, and fix it until the faces are distinct. Do not draw panels before the sheets are approved.

## 4. Panels

- Use ChatGPT's built-in image generation in the chat. One panel per message, so you can fix a single panel.
- **Keep one chat per episode.** ChatGPT can see earlier images in the chat and edit them, which keeps faces and clothes steady.
- **Character sheet first.** Ask for a sheet (front view, side view, three expressions) on a plain background. Look at it, fix it, then reference it: "the same girl as the character sheet above" plus the character block pasted verbatim.
- You can upload your own drawing or photo as a reference. Use only pictures you have the right to use.
- Ask for tall panels ("vertical 2:3 panel" or the closest tall size it offers).

Panel prompt: style line + character block(s) + scene + camera + one light source + state (clothes, props, time of day) + the text rule below. Look at every panel. If a hand, a face or a count is wrong, redraw it from the prompt with that one clause changed; do not stack corrections.

## 5. Words in the pictures

ChatGPT can run Python (code tool) and may be able to open the images it made. If so, the optional `scripts/letter.py` adds exact lettering: attach it to the chat. If not, use the in-image text method below.

**In-image text method (works in any chat).** Put the balloon text in the panel prompt in quotes, exactly as scripted, one balloon at a time: `a white speech balloon above the girl reading exactly: "Hello!"`. Keep it to 8 words and 2 balloons. Then **read every letter back** at full size.

- Latin text usually comes out right. Bangla, Hindi, Arabic, Urdu and long text often have wrong letters: **test one panel first.** If any letter is wrong, do not ship it: ask for the same panel with **empty balloons** and no other text, and tell the user the words will be added in a second step (the optional `scripts/letter.py`, or any assistant with a Python tool, using the lettering spec in `references/lettering.md`).
- Never accept a panel with a misspelled word.

## 6. Publish pack

When all panels are approved, give the user, in this order:

1. A table: panel number, the file name the user should save it as (`p01.png`, `p02.png` ...), and its **alt text** (one or two sentences in the story's language: what happens and who speaks).
2. The story card: title (max 120 characters), summary (max 1000), language, content label, **format: webtoon**, one or two category slugs if known, pen name.
3. The steps from `references/publishing.md`.

Tell the user to save the images from the chat first (long-press or the download button). Never claim anything is published: this skill makes the pack, the user or an admin assistant publishes.

## Rules

- The user must have the right to the pictures: no real people, no copyrighted characters, no living artist's name as the style.
- One image model, one style line, for the whole episode.
- Alt text describes each picture for someone who cannot see it.
