---
name: changelog-writer
description: |
  Turns the git history between two tags into release notes grouped as Added, Changed, Fixed and Removed, in user-facing wording.
  Puts breaking changes first with migration steps and links each entry to its pull request.
  Use when someone says "write the changelog", "release notes for v", "what changed since the last tag", or "draft CHANGELOG.md for this release".
metadata:
  version: "1.0.0"
---

# Changelog writer

## Why it exists
Release notes written from commit subjects read like a developer's diary: "wip", "fix lint", "bump deps", "refactor auth". A user reading them cannot tell what they can now do, what broke, or what to change. A changelog written from the merged pull requests, rewritten for the person who uses the product, lets that person decide whether to upgrade in under a minute.

Three things make the notes useful:
- **Breaking changes come first.** A reader who skips everything else must still see what will fail after upgrading.
- **Each entry says what the user sees.** "Export now includes column headers" beats "refactor csv writer".
- **Every entry links to its change.** A reader who wants detail can follow the link to the pull request.

## Working rules
- Always state the range in the output: from tag X to tag Y, with the number of merged pull requests found.
- Read the pull request title, body and labels before the commit subject. The subject is often a squash message with no context.
- The unit of an entry is one user-visible change. Several commits that make one change become one entry.
- Four groups only: Added, Changed, Fixed, Removed. Deprecations go under Changed. Security fixes go under Fixed.
- Internal work with no user effect is dropped, not listed: refactors, test changes, CI, dependency bumps with no visible change.
- Dates are ISO 8601 (2026-12-08). Versions follow semantic versioning.
- Never write a bare commit hash as an entry. An entry without a pull request link gets flagged in the output, not hidden.
- Wording is checked against the jargon list in `references/user-wording.md`.

## How to work
1. **Confirm the range.** Check that both tags exist and that the new tag points at the commit you expect. Note the previous tag, the new tag and their dates. See `references/collecting-history.md`.
2. **Collect the changes.** List the merged pull requests in the range. Where merge commits are missing, parse the `(#123)` suffix of squash-merged subjects. Keep the list with its numbers.
3. **Read each one.** For each pull request, read the title, body and labels. Open the diff only when the title and body do not say what the user sees.
4. **Classify.** Put each change into Added, Changed, Fixed, Removed, or drop it as internal. A change that removes or renames a setting, option, endpoint or command is breaking and gets its own treatment in step 6.
5. **Rewrite each entry** as one line in user wording, starting with the feature, screen or command the user knows. Use `references/user-wording.md`.
6. **Write breaking changes.** For each breaking change, write one sentence on what stops working and a numbered migration list of the exact steps. Place the block before the first group heading.
7. **Assemble and check.** Put the version under its date, newest first, with empty groups removed. Insert it at the top of `CHANGELOG.md`. Run `python -I scripts/lint_changelog.py CHANGELOG.md`.
8. **Fix and re-run.** Fix every FAIL. Decide on each WARN and note in the output why it was kept. Run again until there are no FAILs and the score is at least 90.

## Output spec
- A `CHANGELOG.md` in Keep a Changelog form: a `# Changelog` title, then version sections `## [X.Y.Z] - YYYY-MM-DD`, newest first, with an optional `## [Unreleased]` section at the top.
- Inside a version: an optional **Breaking changes** block, then `### Added`, `### Changed`, `### Fixed` and `### Removed` where each has at least one entry.
- Each entry is one bullet ending with its pull request link, for example `- Export now includes column headers ([#412](https://example.test/pull/412))`.
- A short run summary for the reader of the notes: the range, the count of pull requests read, the count dropped as internal, and any entry without a link.

## 1. State the range before the notes
Before: "Release notes for 2.4.0."
After: "Range v2.3.1..v2.4.0, 37 merged pull requests, 9 dropped as internal, 28 entries."
The range tells the reader what was included and makes a missing change easy to find.

## 2. Read the pull request, not only the subject
Before: Commit "misc fixes" becomes "Various fixes."
After: The pull request "Stop export dropping the header row on empty sheets" becomes "Fixes export losing the header row when a sheet is empty."

## 3. Four groups only
Before: `### Security`, `### Deprecated`, `### Performance`.
After: A security fix goes under Fixed, a deprecation goes under Changed with the replacement named, and a speed-up goes under Changed with the measured difference.

## 4. One user-visible change, one entry
Before: Three bullets for the same feature, from three commits.
After: One bullet that names the feature and what changed for the user.

## 5. Drop internal work
Before: "Refactor the auth module into three files." "Bump lint config." "Add unit tests for parser."
After: None of these appear. If the refactor changed how a user logs in, the login change is listed under Changed.

## 6. Breaking changes first, with steps
Before: A renamed config key listed as "Changed: renamed timeout key" at the bottom of Changed.
After:

```markdown
## [3.0.0] - 2026-12-08

**Breaking changes**

The `timeout` setting is renamed to `timeout_ms` and now takes milliseconds. Configs using `timeout` stop loading.

1. Rename `timeout` to `timeout_ms` in every config file.
2. Multiply the value by 1000, because the unit changed from seconds to milliseconds.
3. Run `tool config check` and confirm it reports no errors.

### Changed
- Breaking: timeouts are now set in milliseconds ([#412](https://example.test/pull/412))
```

## 7. Link every entry to its change
Before: "- Export now includes headers"
After: "- Export now includes headers ([#418](https://example.test/pull/418))"
If there is no pull request, write the entry, leave the link out, and flag it in the run summary. Do not replace it with a commit hash.

## 8. Users read verbs they can see
Before: "Improved performance of the reconciliation subsystem."
After: "Sync finishes about 40 percent faster on accounts with more than 10,000 items."
Give the number when a number was measured. Give the screen or command when it is known.

## 9. Name the thing the user knows
Before: "Modified the payload schema for the webhook dispatcher."
After: "Webhook payloads now include the event time in UTC."

## 10. Keep security detail out of the entry
Before: "Fixes an SQL injection in the search endpoint that allowed reading any table."
After: "Fixes a search problem that could return data from other accounts. Upgrade to 2.4.1." Link the advisory if one exists. Exploit steps stay out of the notes.

## 11. Removed means gone in this release
Before: "Removed: the old export format (still works but will be dropped later)."
After: The old format is listed under Changed as deprecated with its replacement, and under Removed only in the release that deletes it.

## 12. Empty groups are removed
Before: A `### Removed` heading with nothing under it.
After: The heading is deleted. Keeping empty groups makes a release look thinner than it is and breaks the lint.

## 13. Newest version first, Unreleased on top
Before: 2.3.0 above 2.4.0, or an Unreleased section below the last tag.
After: `## [Unreleased]` at the top when work is pending, then 2.4.0, 2.3.1, 2.3.0 in that order.

## 14. Dates are real dates
Before: `## [2.4.0] - December 8th`
After: `## [2.4.0] - 2026-12-08`
Use the tag's date, or the release day if the tag is not yet created.

## 15. Plain words, no internal jargon
Before: "Squash the rebase conflicts in the codemod for the tsconfig path resolver."
After: Dropped as internal, or "Imports from path aliases resolve correctly in the editor." The list of words that fail the check is in `references/user-wording.md`.

## 16. No duplicated entries across versions
Before: The same fix listed under 2.4.0 and again under 2.4.1, because the second release cherry-picked it.
After: The fix is listed once, under the first version where users got it. A later backport note goes in the later version only if the user must act.

## 17. Be exact about defaults and limits
Before: "Default limits were changed."
After: "The default upload limit is now 25 MB, up from 10 MB."

## 18. Check against the previous notes
Before: The new version repeats an entry already published in the last release.
After: Before writing, search the existing CHANGELOG.md for the pull request numbers in range. Any number already listed is removed from the new draft, and the run summary says how many were already published.

## When not to act
- The repository has no tags or the range is unclear. Ask for the two tags. Do not guess a range from dates.
- The project keeps release notes in another system, such as release pages or a docs site. Write the text, and ask where it should go.
- The user wants marketing copy. This skill writes plain release notes. A launch post is a separate task.
- A pull request body is empty and the diff is large. Ask the author for one line, or mark the entry as needing review. Do not invent the user impact.
- The change is a security disclosure before the advisory is public. Hold the entry until the advisory is published.

## What to return
- The range, the count of pull requests read, the count dropped as internal.
- The new version section, ready to paste.
- The path to the updated `CHANGELOG.md`.
- The lint score, for example "Score: 95/100", with each WARN kept and one sentence on why.
- Any entry without a pull request link, listed by its text.

## References
- `references/keep-a-changelog-format.md`: the file layout, header rules, group rules and a complete example.
- `references/user-wording.md`: how to turn a pull request into a user line, before and after examples, and the jargon list the checker uses.
- `references/collecting-history.md`: git and gh commands to find tags, list merged pull requests in a range, and spot breaking changes.
- `scripts/lint_changelog.py`: dependency-free checker for the changelog file. Run `python -I scripts/lint_changelog.py CHANGELOG.md`. Samples are in `scripts/examples/`.
