# Collecting the history for a release

Commands for a repository on Git. Replace the tag names with the real ones. Each step is read-only.

## 1. Confirm the tags

```sh
git tag --list --sort=-v:refname | head -n 10
git log -1 --format='%H %ad %s' --date=short v2.4.0
git log -1 --format='%H %ad %s' --date=short v2.3.1
```

Check that the new tag points where the release should. If the tag does not exist yet, use `HEAD` and note the release date as today.

## 2. List the commits in the range

```sh
git log v2.3.1..v2.4.0 --no-merges --pretty=format:'%h %s' 
```

This is the raw list. It is a starting point, not the changelog. Squash-merged pull requests show up as one subject with `(#123)` at the end.

## 3. Find the pull requests

For squash or rebase merges, take the number from the subject:

```sh
git log v2.3.1..v2.4.0 --no-merges --pretty=format:'%s' \
  | grep -oE '\(#[0-9]+\)' | tr -d '()#' | sort -un
```

For merge commits, use the first-parent history so each pull request appears once:

```sh
git log v2.3.1..v2.4.0 --merges --first-parent --pretty=format:'%s'
```

When the GitHub CLI is available, read each pull request's title, body and labels:

```sh
gh pr view 418 --json number,title,body,labels,mergedAt,url
```

Or list merged pull requests by date, when the tags are dated:

```sh
gh pr list --state merged --search "merged:2026-11-20..2026-12-08" --limit 200 \
  --json number,title,labels,url
```

Use the date search only to find candidates. Confirm each one is in the tag range by its merge commit.

## 4. Spot breaking changes

Look for the marks a team already uses:

```sh
git log v2.3.1..v2.4.0 --pretty=format:'%h %s%n%b---' | grep -iE 'BREAKING CHANGE|^[a-z]+(\(.+\))?!:'
```

Also read the pull request labels for one named "breaking" or "major". A breaking change can hide in a rename or a changed default with no marker, so read the diffs of config, API and CLI files for the range.

## 5. Read the diff only when needed

```sh
gh pr diff 418 --name-only
gh pr diff 418 | head -n 200
```

Open the diff when the title and body do not name what the user sees. Stop once you can write the user line.

## 6. Check what was already published

Before writing, list the pull request numbers already in `CHANGELOG.md`:

```sh
grep -oE '#[0-9]+' CHANGELOG.md | sort -u
```

Remove any number in the new draft that already appears in an older version.

## 7. Record the counts

Keep three numbers for the run summary:

- merged pull requests or commits read,
- dropped as internal,
- entries written, and how many have no pull request link.
