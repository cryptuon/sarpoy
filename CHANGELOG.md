# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

Sarpoy has no tagged releases yet. It is an early prototype: not buildable from a clean checkout yet (#2), not deployed and not audited.

### Added

- `sarpoy-api` (FastAPI + TortoiseORM): wallet sign-in with nonce signatures and JWT, puzzle (bot) management, chat sessions with cost tracking, and a `SarpoyClient` for the Solana program.
- Anchor program instructions `initialize_bot`, `send_message` (rising per-message fee), `submit_solution` and `close_bot`.
- `sarpoy-ui` (Nuxt 3): puzzle browsing, chat, puzzle creation and leaderboard pages.
- MkDocs documentation, `AGENTS.md`, issue templates and a public roadmap.
- CI: Python compile and ruff checks for fatal errors.

### Changed

- README and roadmap state the prototype status, custody limits and the absence of a token plainly.

### Fixed

- Demo answers and clues stay together, and progress is isolated per chat (#33).
- Recent solves are matched before the leaderboard board type, avoiding a spurious 400 (#32).
- Undefined `Optional` in `SendMessageRequest`.

[Unreleased]: https://github.com/cryptuon/sarpoy/commits/main
