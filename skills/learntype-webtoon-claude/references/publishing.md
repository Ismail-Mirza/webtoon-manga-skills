# Publishing to story.learntype.app with the LearnType MCP

The LearnType MCP must be connected (its tools start with `mcp__learntype__` or are named `save_story`, `save_story_episode`, and so on). If it is not connected, stop and give the user a **publish bundle**: the strips in order, `panels.json` (an alt text per strip), title, summary, language, content label, and this list of steps.

## Get the pictures to an https address first

The MCP fetches pictures from an https link (JPEG, PNG or WebP, up to 5 MB each). It also accepts base64, but that is only for very small files. Host the strips anywhere public and direct (a bucket, a file host, or `upload_file_from_url` / `upload_file` to the site's own storage), and use those links as `sourceUrl`.

## Steps (every step makes a draft; nothing is public)

1. `list_story_authors`. Reuse the pen name the user chose, or `save_story_author` (penName, lang, bio).
2. `save_story` with `authorId`, `lang`, `title`, `summary`, `contentLabel`, **`format: "webtoon"`**, `categories` (slugs from `list_stories`). Keep the returned story id. A story's language cannot be changed later.
3. `save_story_episode` with `storyId` and `title`. Keep the episode id. It starts as a draft.
4. `add_story_episode_images` with the episode id and `panels: [{ sourceUrl, alt }, ...]` in reading order (up to 60). It stops at the first failure and says how many were added: re-send only the rest. (If that tool is missing, call `add_story_episode_image` once per strip.)
5. `set_story_cover` with a tall 3:4 picture.
6. Read the episode back with `save_story_episode` (episodeId only) and check the strips are in order.
7. **Stop and show the user** the draft and its link. Publish only after they say yes: `set_story_episode_status` with `action: "ready"` (then `schedule_story_publish` for a time) or `"publish"` (live now).

Edits to a published episode are live at once, and `save_story_episode` with `blocks` replaces the whole episode: a picture left out of `blocks` is deleted for good. Read first, then edit.
