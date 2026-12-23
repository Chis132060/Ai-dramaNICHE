# Ai-dramaNICHE — Pinoy Serye Studio

Turn a one-line idea into a scroll-stopping Filipino mini-drama series. This repository is a repository-first toolkit for original Tagalog, Taglish and Bisaya AI stories: bibles, episodes, hooks, adult chemistry, cliffhangers, image prompts, motion prompts, voice notes, editing guidance and publishing copy.

The tone is intimate, tense and highly watchable. It creates the pull of a teleserye—unfinished promises, charged pauses, risky choices and reveals—without explicit sexual content, coercion, real-person likenesses or copied creator identities.

## Quick start

The source of truth is always the repository. Put your series bible and episode history in `series/<slug>/`; the prompt workflow reads those files before it writes a continuation.

| Your tool | What to do |
|---|---|
| Any chat AI | Paste `dist/system-prompt-full.md` as the instructions or first message |
| Chat AI with a character limit | Use `dist/system-prompt-short.md` and attach the `knowledge/` files |
| Coding agent | Open this folder; it starts from `AGENTS.md` |
| Claude app | At claude.ai/plugins choose Add, then "Upload plugin", and pick `dist/pinoy-serye-writer.skill` |

Then use the task prompts in `prompts/`.

### Load existing canon

Before writing Episode 2 or later, print the bible, previous episode and relevant guidance:

```bash
python scripts/repository_context.py --series kasunduan --episode 2
```

If the AI runtime cannot read the repository or run the helper, attach the output or the relevant files. The system prompt never pretends it fetched files it cannot access.

## Production flow
1. Series bible (`prompts/01`)
2. Episode script (`prompts/02`)
3. Review (`prompts/04`)
4. Shot prompts (`prompts/03`)
5. Images, video, voice, edit, publish (`knowledge/04` to `08`)
6. Rebuild the generated system prompt and skill package (`python scripts/build.py`)

## Structure
```
knowledge/   the craft guides (edit these)
prompts/     copy-paste prompts
templates/   blank bible and episode
series/      your shows, with one sample
skill/       skill definition
scripts/     build.py, new_series.py, repository_context.py
dist/        generated files (do not edit by hand)
```

## Commands
```
python scripts/new_series.py "Lihim"
python scripts/repository_context.py --series lihim --episode 1
python scripts/build.py
```

## Content and originality guardrails

All romantic threads use adults aged 21 or older. Chemistry is mutual and independent of housing, money, employment or authority. Keep the camera and prose focused on faces, hands, meaningful objects and rooms; do not generate explicit sexual content, real-person likenesses, copied page identities or watermarks. Label every result as AI-generated and fictional, and check the platform’s current policies before publishing.

## Repository description

See [`REPOSITORY_DESCRIPTION.md`](REPOSITORY_DESCRIPTION.md) for a short GitHub description and a longer About-page version.
