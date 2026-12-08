# Keep a Changelog format, as used by this skill

Based on the Keep a Changelog layout, restricted to four groups so every entry has one of four homes.

## File layout

```markdown
# Changelog

Notes for each release, newest first.

## [Unreleased]

### Added
- Pending entry ([#430](https://example.test/pull/430))

## [2.4.0] - 2026-12-08

### Added
- Export can include a header row ([#418](https://example.test/pull/418))

### Changed
- Sync finishes about 40 percent faster on accounts with more than 10,000 items ([#421](https://example.test/pull/421))

### Fixed
- Export no longer drops the header row on empty sheets ([#419](https://example.test/pull/419))

### Removed
- The legacy CSV exporter is gone; use the new exporter in Settings ([#422](https://example.test/pull/422))

## [2.3.1] - 2026-11-20

### Fixed
- Login stays signed in after the browser restarts ([#405](https://example.test/pull/405))
```

## Header rules

- Title: `# Changelog` on the first line.
- Version: `## [X.Y.Z] - YYYY-MM-DD`. The brackets are required. The date follows a hyphen with one space on each side.
- Unreleased: `## [Unreleased]` with no date. It sits at the top when present.
- Version numbers use semantic versioning: major for breaking changes, minor for additions, patch for fixes.
- Pre-release tags such as `2.5.0-rc.1` are allowed in the header. Use the date of the tag.

## Group rules

| Group | Holds | Does not hold |
|---|---|---|
| Added | New features, new options, new commands, new screens | Fixes to existing features |
| Changed | Behaviour changes, performance changes, deprecations with their replacement, dependency changes a user sees | Breaking changes that also belong in the breaking block |
| Fixed | Bugs fixed, security fixes described without exploit detail | New behaviour |
| Removed | Features, options or commands deleted in this release | Deprecations (those go under Changed) |

Rules that the checker enforces:

- Only the four group names above. Any other `###` heading fails.
- A group heading with no entry under it fails. Delete the heading.
- A group name appears at most once per version.

## Breaking changes block

When a version has a breaking change, put a block before the first group heading:

```markdown
## [3.0.0] - 2026-12-08

**Breaking changes**

One sentence on what stops working.

1. First migration step.
2. Second migration step.

### Changed
- ...
```

Marking: each breaking entry starts with `Breaking:` in its bullet, for example `- Breaking: the timeout setting is now in milliseconds ([#412](...))`. The prefix stays in the published text, because it is how readers scan for breaking changes and how the checker finds them. A version with a `Breaking:` entry must have the block above; a block with no marked entry is allowed.

## Entry rules

- One bullet per user-visible change.
- Start with what the user sees: the feature, the screen, the command or the setting.
- End with the pull request link in parentheses.
- No commit hashes as the whole line, and no hash at the start of a line.
- No internal jargon. See `user-wording.md`.

## Ordering

- Versions: newest first.
- Inside a version: Added, Changed, Fixed, Removed in that order, so the most visible group comes first.
- Entries inside a group: most visible first. When unsure, keep pull request order.
