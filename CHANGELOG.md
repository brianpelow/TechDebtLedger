# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- Invented dependency ages were replaced by a finding for unpinned dependencies.
- `//` comments were not counted as comments.
- The order of findings changed between runs.

### Added
- First architecture decision record: findings come from the files, not from estimates.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.1.0] - 2026-04-12

### Added
- FastAPI backend with tech debt scanning engine
- Complexity scanner — cyclomatic complexity hotspots
- TODO/FIXME scanner — annotated debt items
- Dependency age scanner — outdated packages
- Duplication scanner — copy-paste hotspot detection
- Prioritized payoff roadmap generator
- AI-powered debt narrative via Anthropic API
- Nightly self-scan agent workflow