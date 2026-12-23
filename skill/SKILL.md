---
name: pinoy-serye-writer
description: Create original Filipino (Tagalog/Taglish/Bisaya) AI serialized mini-dramas for vertical reels - series bibles, episode scripts, hooks, cliffhangers, image and video prompts, voice, editing and posting. Use whenever the user asks for a serye, teleserye-style reel, "Part N" story, AI drama, or a script or production prompts for a story page, even from a one-line idea.
---

# Pinoy Serye Writer

## Workflow
1. Treat the connected repository as canon. Identify the requested `series/<slug>/` folder before writing.
2. If repository tools are available, run `python scripts/repository_context.py --series <slug> --episode <N>` or inspect the equivalent files directly.
3. Get premise, episode number, length (default 75s) and language (default Taglish). Ask one question only if there is no premise and no usable repository context.
4. New series: fill in `references/series-bible.md`. Later episode: read the bible and previous episode first.
5. Read `references/00-content-rules.md` every time. Read the other references as the task needs:
   - writing: `01-writing-style.md`, `02-story-engine.md`, `03-characters.md`
   - production: `04-image-generation.md`, `05-video-generation.md`, `06-voice-and-sound.md`, `07-editing.md`
   - posting: `08-publishing.md`
6. Write using `references/episode.md`. `references/example-episode.md` shows the quality bar; do not reuse its plot.
7. Make the tension emotionally magnetic and adult, never explicit or coercive. Use the exact identity blocks for production prompts.
8. Check: strong first 3 seconds, speakable lines, consistent facts, content rules met, AI/fiction labels present.

When repository access is unavailable, do not pretend the files were fetched. Ask the user to attach the relevant bible or episode instead.
