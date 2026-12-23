# Repository-first workflow

The repository is the source of truth for every continuing series. The model should read local files before it writes story content.

## Source map

- `series/<slug>/bible.md`: canon, cast, visual identity blocks, secrets and episode log.
- `series/<slug>/episodes/epNN-script.md`: finished episode script.
- `series/<slug>/episodes/epNN-shots.md`: image and motion prompts for that episode.
- `knowledge/`: craft and content-safety guidance.
- `prompts/`: reusable task prompts.
- `templates/`: blank files for new series and episodes.
- `dist/`: generated packages; do not edit by hand.

## Retrieval protocol

1. Find the series folder from the user’s title or slug.
2. Read the bible before any episode.
3. For Episode N, read Episode N-1’s script and shot prompts first. If N is 1, there is no previous episode.
4. Read the relevant knowledge files for the requested task.
5. If a required file is missing, state the exact path and ask for it. Do not fabricate canon.

The helper command below prints the same context in a compact, auditable bundle:

```bash
python scripts/repository_context.py --series kasunduan --episode 2
```

## Write-back protocol

When the runtime can write to the repository, save new work under the selected series folder and update the bible’s episode log. Re-run `python scripts/build.py` after changing `knowledge/`, `prompts/`, `templates/` or `skill/`.
