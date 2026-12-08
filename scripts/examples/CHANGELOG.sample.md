# Changelog

All notable changes to this project are listed here, newest first.

## [Unreleased]

### Added
- Scheduled exports can repeat weekly ([#433](https://example.test/pull/433))

## [3.0.0] - 2026-12-08

**Breaking changes**

The `timeout` setting is renamed to `timeout_ms` and now takes milliseconds. Configs using `timeout` stop loading.

1. Rename `timeout` to `timeout_ms` in every config file.
2. Multiply the value by 1000, because the unit changed from seconds to milliseconds.
3. Run `tool config check` and confirm it reports no errors.

### Added
- Export can include a header row ([#418](https://example.test/pull/418))

### Changed
- Breaking: timeouts are now set in milliseconds ([#412](https://example.test/pull/412))
- Sync finishes about 40 percent faster on accounts with more than 10,000 items ([#421](https://example.test/pull/421))

### Fixed
- Export no longer drops the header row on empty sheets ([#419](https://example.test/pull/419))
- Login stays signed in after the browser restarts ([#405](https://example.test/pull/405))

### Removed
- The legacy CSV exporter is gone; use the exporter in Settings ([#422](https://example.test/pull/422))

## [2.3.1] - 2026-11-20

### Fixed
- Search no longer returns data from other accounts. Upgrade to 2.3.1. ([#401](https://example.test/pull/401))
