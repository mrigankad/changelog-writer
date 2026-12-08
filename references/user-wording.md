# User wording for release notes

The reader of a changelog is a user who wants to know what changes for them. Write for that person.

## Test for each entry

Read the entry aloud to someone who uses the product but does not build it. They should be able to answer:

1. What can I do now, or what looks different?
2. Do I need to do anything?

If neither answer is clear, rewrite. If the entry has no answer to either, it probably belongs in the dropped list.

## Pattern

`[Screen, feature or command] [what changed for the user] ([#pr])`

Examples of the pattern:

- Export can include a header row
- Sync finishes faster on large accounts
- Login stays signed in after a browser restart
- The legacy exporter is removed

## Before and after

| Pull request title or commit | Entry |
|---|---|
| "wip: csv header refactor" | Export can include a header row |
| "fix lint in export module" | Dropped (internal) |
| "perf: batch sync queries" | Sync finishes about 40 percent faster on accounts with more than 10,000 items |
| "misc fixes" | Dropped until the pull request body names the user-visible change |
| "Stop export dropping the header row on empty sheets" | Export no longer drops the header row on empty sheets |
| "Remove legacy exporter (deprecated 2.2)" | The legacy CSV exporter is removed; use the exporter in Settings |
| "bump react to 19.1" | Dropped, unless the update changes something the user sees |
| "Replace session token format" | Breaking: sessions from before 2.4 must sign in again |

## Words to avoid

The checker fails an entry that contains any of these words as a whole word, ignoring case:

- WIP, hotfix, fixup, squash, rebase, cherry-pick
- eslint, tsconfig, linter, codemod, monorepo
- mock, stub, TODO, sha
- Conventional commit prefixes at the start of an entry: `feat:`, `fix:`, `chore:`, `refactor:`, `ci:`, `perf:`, `docs:`, optionally with a scope in brackets

When an internal word is the only way to describe a change, the change is probably internal. Drop it, or describe the user effect instead.

## Verbs

- Use the present tense: "Export includes", not "Added export of".
- Start with the noun the user knows, then the verb: "Login stays signed in", not "Fixed the sign-in session".
- Do not start every entry with the same verb. Repetition makes the list hard to scan.

## Numbers and limits

- Give a number when it was measured or when a limit changed: "25 MB, up from 10 MB".
- Give the unit.
- Do not give an estimate as a fact. "About 40 percent faster on the benchmark in the pull request" is honest. "40 percent faster" with no source is not.

## Security entries

- Say what the user should do: upgrade, sign in again, rotate a key.
- Do not describe the exploit or the steps to reproduce.
- Link the advisory once it is public.

Good: "Fixes a search problem that could return data from other accounts. Upgrade to 2.4.1."
Bad: "Fixes SQL injection in /search by escaping the sort parameter, which allowed UNION queries."

## Deprecations

A deprecation is a change. List it under Changed, name the replacement and the version it will be removed in.

Good: "The legacy exporter is deprecated and will be removed in 3.0. Use the exporter in Settings."

## Vague entries

These fail the checker as WARN when they stand alone: "various fixes", "misc", "minor fixes", "some fixes", "bug fixes", "improvements", "updates", "small changes". Replace each with the specific change or drop it.
