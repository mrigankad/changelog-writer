<p align="center"><img src="assets/logo.png" width="88" alt="changelog-writer logo"></p>
<h1 align="center">changelog-writer</h1>
<p align="center">Turns git history between two tags into grouped release notes, breaking changes first with migration steps.</p>
<p align="center"><a href="https://github.com/mrigankad/changelog-writer/releases"><img src="https://img.shields.io/github/v/release/mrigankad/changelog-writer?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="changelog-writer"></p>
## What it does
Turns the git history between two tags into release notes grouped as Added, Changed, Fixed and Removed, in user-facing wording. Puts breaking changes first with migration steps and links each entry to its pull request. Use when someone says "write the changelog", "release notes for v", "what changed since the last tag", or "draft CHANGELOG.md for this release".

## How it works
1. **Confirm the range.** Check that both tags exist and that the new tag points at the commit you expect. Note the previous tag, the new tag and their dates. See `references/collecting-history.md`.
2. **Collect the changes.** List the merged pull requests in the range. Where merge commits are missing, parse the `(#123)` suffix of squash-merged subjects. Keep the list with its numbers.
3. **Read each one.** For each pull request, read the title, body and labels. Open the diff only when the title and body do not say what the user sees.
4. **Classify.** Put each change into Added, Changed, Fixed, Removed, or drop it as internal. A change that removes or renames a setting, option, endpoint or command is breaking and gets its own treatment in step 6.
5. **Rewrite each entry** as one line in user wording, starting with the feature, screen or command the user knows. Use `references/user-wording.md`.
6. **Write breaking changes.** For each breaking change, write one sentence on what stops working and a numbered migration list of the exact steps. Place the block before the first group heading.
7. **Assemble and check.** Put the version under its date, newest first, with empty groups removed. Insert it at the top of `CHANGELOG.md`. Run `python -I scripts/lint_changelog.py CHANGELOG.md`.
8. **Fix and re-run.** Fix every FAIL. Decide on each WARN and note in the output why it was kept. Run again until there are no FAILs and the score is at least 90.

## Install
```sh
git clone https://github.com/mrigankad/changelog-writer ~/.claude/skills/changelog-writer
```
Restart Claude Code, then ask for it by name or run `/changelog-writer`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/lint_changelog.py scripts/examples/CHANGELOG.bad.md
```

## The rules (18)
| # | Rule |
|---|---|
| 1 | State the range before the notes |
| 2 | Read the pull request, not only the subject |
| 3 | Four groups only |
| 4 | One user-visible change, one entry |
| 5 | Drop internal work |
| 6 | Breaking changes first, with steps |
| 7 | Link every entry to its change |
| 8 | Users read verbs they can see |
| 9 | Name the thing the user knows |
| 10 | Keep security detail out of the entry |
| 11 | Removed means gone in this release |
| 12 | Empty groups are removed |
| 13 | Newest version first, Unreleased on top |
| 14 | Dates are real dates |
| 15 | Plain words, no internal jargon |
| 16 | No duplicated entries across versions |
| 17 | Be exact about defaults and limits |
| 18 | Check against the previous notes |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/collecting-history.md` | collecting history |
| `references/keep-a-changelog-format.md` | keep a changelog format |
| `references/user-wording.md` | user wording |
| `scripts/lint_changelog.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
