---
name: webtoon-manga-gemini
description: "Make a webtoon (vertical scroll) or manga (right-to-left pages) episode inside Gemini chat, with no API key and no setup: script, character sheets, drawings with Gemini's built-in image generation, and a finished delivery pack. Use when asked for a webtoon, manga, comic strip or comic page in Gemini."
license: MIT
compatibility: Works in the Gemini app (gemini.google.com) using its built-in image generation. No API key, no installs.
metadata:
  version: "2.0"
---

# Webtoon and Manga Maker for Gemini

Make a webtoon or manga episode entirely in the Gemini app (gemini.google.com), with Gemini image generation (the "Nano Banana" image model in the chat). At the end you give the user a **delivery pack**.

## Pick the format (ask once)

- **Webtoon:** a vertical scroll for phones. Tall panels one after another, a pause is blank space, color by default, left to right.
- **Manga:** pages read **right to left** (Japanese order), usually black and white with screentone, about 4 to 7 panels a page, 2:3 portrait pages.

Ask in one message, each with a default, then work without asking again: format, story idea, language of the dialogue, reader age (default teen), mood, cast size (max 3), length (webtoon default 24 panels, manga default 8 pages), content rating. If the user has no idea, offer three one-line stories.

## 1. Script

Webtoon: numbered panels. Manga: numbered pages, each with numbered panels. For each: shot, what is shown, who speaks, the exact words (see `references/craft.md`). Dialogue is short: at most 8 words a balloon, 2 balloons a panel. Read the words alone: the story must still make sense. Show the script and wait for a yes or changes before drawing.

## 2. Style line and character sheets

Write one **style line** (webtoon: "clean line art, flat soft colors, warm light, simple backgrounds". Manga: "black and white manga, screentone shading, clean inked lines, dynamic angles") and one **character block** per character. Draw each character sheet first, look at it, and fix it until the faces are distinct. Do not draw story drawings before the sheets are approved.

## 3. Drawings

- Use Gemini's built-in image generation in the chat. One panel (webtoon) or one page (manga) per message.
- **Keep one chat per episode.** Gemini remembers earlier images in the same chat and can edit them, which keeps faces and clothes steady.
- **Character sheet first.** Ask for a sheet (front view, side view, three expressions) on a plain background. Look at it, change it until it is right, then keep it in the chat. For every drawing say "the same girl as in the character sheet above" and paste the character block.
- You can upload your own drawing or photo as a reference ("draw this character in the style of the style image"). Use only pictures you have the right to use.

- **Webtoon:** one tall panel per message ("vertical 2:3 panel").
- **Manga:** one whole page per message ("manga page, portrait 2:3, N panels in this layout: ..."), describing each panel in reading order, right to left, top to bottom. If the layout comes out wrong, ask for fewer panels or draw panel by panel.

Prompt: style line + character block(s) + scene + camera + one light source + state (clothes, props, time of day) + the text rule below. Look at every drawing. If a hand, a face or a count is wrong, redraw it with that one clause changed; do not stack corrections.

## 4. Words in the pictures

If your Gemini chat can run code and open the generated images, the optional `scripts/letter.py` adds exact lettering. Most chats cannot: use the in-image text method below.

**In-image text method (works in any chat).** Put the balloon text in the prompt in quotes, exactly as scripted, one balloon at a time: `a white speech balloon above the girl reading exactly: "Hello!"`. Keep it to 8 words and 2 balloons a panel. Then **read every letter back** at full size.

- Latin text usually comes out right. Bangla, Hindi, Arabic, Urdu, Japanese, Chinese and long text often have wrong letters: **test one drawing first.** If any letter is wrong, do not ship it: ask for the same drawing with **empty balloons** and no other text, and tell the user the words will be added in a second step (the optional `scripts/letter.py`, or any assistant with a Python tool, using the spec in `references/lettering.md`).
- Never accept a drawing with a misspelled word.

## 5. Delivery pack

When everything is approved, give the user: a table (number, the file name to save it as: `p01.png`, `p02.png` ...), and for each an **alt text** (one or two sentences: what happens and who speaks); the title, a one-line summary, the language, the format (webtoon or manga, and the reading direction); and credits. Tell the user to save every image from the chat first. For where it can go, see `references/delivery.md`. Never claim anything is published.

## Rules

- The user must have the right to the pictures: no real people, no copyrighted characters, no living artist's name as the style.
- One image model, one style line, for the whole episode.
- Alt text describes each picture for someone who cannot see it.
