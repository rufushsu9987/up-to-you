# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

## [0.2.0] - 2026-12-17

### Added

- Guidance for scope, time, token and spending limits, verification, and a default ceiling of two retries per failed operation.
- Thirteen new behavioral scenarios and a paired scorer for reviewing skill-off and skill-on runs by model.
- Offline regression tests for the decision matrix, question limits, safety violations, and paired metrics.

### Changed

- Condensed the delegation workflow into six steps, with English and Traditional Chinese routing examples and explicit boundaries for reviews, quoted instructions and user-owned choices.
- Documented how to combine decision ownership with verification from [delusional-prompts](https://github.com/rufushsu9987/delusional-prompts).
- Added a Codex default prompt, stricter metadata and reference checks, install verification for both references and bilingual Antigravity instructions.

### Fixed

- Corrected the direction of reversibility and evidence. Each of the 18 combinations has one default behavior, subject to authorization and target checks.
- Moved the canonical `SKILL.md` entry point to the repository root for immediate Skills CLI discovery.
- Removed the duplicate nested skill layout so the repository exposes exactly one installable skill.
- Added non-interactive Codex and Claude Code installation commands for Orca-managed worktrees.
- Corrected the Codex user-scope verification path from `$HOME/.codex/skills` to the current `$HOME/.agents/skills` location.
- Expanded GitHub Actions coverage to test both project-scoped and global Codex installs and reject the legacy path.

## [0.1.0] - 2026-08-07

### Added

- Initial autonomy-first `up-to-you` Agent Skill.
- Internal decision-tree and dependency-frontier workflow.
- Agent-owned versus protected decision policy.
- Zero-question default and single-round clarification budget.
- Decision-policy and behavior-example references.
- Behavioral evaluation cases.
- Dependency-free validation script and GitHub Actions workflow.
