# Contributing to changelog-writer

- The four group names are fixed: Added, Changed, Fixed, Removed. A change to that list must update the SKILL.md, `references/keep-a-changelog-format.md` and `scripts/lint_changelog.py` together.
- Add a jargon word only when it is clearly internal. Update `references/user-wording.md` with it.
- Run the checker on both samples before a pull request: `python -I scripts/lint_changelog.py scripts/examples/CHANGELOG.sample.md` should score 100, and the bad sample should keep its FAILs.
- No dashes in prose, no names of companies or people, no AI tool named as the maker of content.
