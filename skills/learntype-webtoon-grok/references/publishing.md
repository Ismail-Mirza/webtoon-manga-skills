# Publishing the pack to story.learntype.app

Panels are separate pictures, up to 60 per episode, JPEG, PNG or WebP, 5 MB or less each. They display in order, edge to edge, so for a pause leave blank space at the top or bottom of a panel. Everything below makes a **draft**: nothing is public until an admin presses publish.

## A. By hand in Story Studio (no assistant needed)

1. Sign in to learntype.app as an admin and open **Admin, Story Studio**.
2. Create or pick the author (the pen name). Create the story: title, summary, language, content label, format **Webtoon**, categories.
3. Create the episode, then add the pictures in reading order, with each alt text from the table.
4. Set the cover (a tall 3:4 picture is best).
5. Open the draft, check the order on a phone, then publish or schedule it.

## B. With an assistant that has the LearnType MCP (Claude Code, Claude, or ChatGPT with the connector)

Paste the pack and say: "Publish this as a draft to LearnType Stories." The assistant uses, in order: `list_story_authors` (or `save_story_author`), `save_story` with `format: "webtoon"`, `save_story_episode`, `add_story_episode_images` with the panels as https links in reading order (the pictures must first be at public https addresses), `set_story_cover`. It stops at the draft and asks before publishing.

If the MCP is connected in this chat, do B yourself. Otherwise give the user A and B.
