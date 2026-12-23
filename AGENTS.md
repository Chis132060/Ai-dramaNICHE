# Instructions for AI agents

1. Read `prompts/00-core-instructions.md`, `knowledge/00-content-rules.md` and `knowledge/09-repository-workflow.md` first.
2. Before writing a continuation, run `python scripts/repository_context.py --series <slug> --episode <N>` or read the equivalent repository files directly.
3. Treat `series/<name>/bible.md` and its episode history as canon. Never invent missing facts; report the exact missing path.
4. Read other `knowledge/` files as the task needs.
5. Keep each series in `series/<name>/`: `bible.md` and `episodes/epNN-script.md`, `epNN-shots.md`.
6. After writing an episode, update the episode log in the bible.
7. After editing `knowledge/`, `prompts/`, `templates/` or `skill/`, run `python scripts/build.py`. Do not edit `dist/` by hand.
