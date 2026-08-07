# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Fixed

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
