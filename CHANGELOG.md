# Changelog

All notable changes to `compliance-ActiveACO` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Regenerate `uv.lock` for `activeaco` and check it against `pyproject.toml` in CI.
- Point the contributor commands at `tests/` and distinguish current dependency
  pins from the October 2026 producer environment.
- Pin manuscript workflow actions to the revisions used by the test workflow.
- Remove the tracked coverage database and ignore local coverage data files.

## [0.1.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
