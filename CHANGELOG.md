# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Fixed

- Moved the canonical `SKILL.md` entry point to the repository root for immediate Skills CLI discovery.
- Removed the duplicate nested skill layout so the repository exposes exactly one installable skill.
- Added non-interactive Codex and Claude Code installation commands for Orca-managed worktrees.
- Added an official Skills CLI discovery and installation smoke test to GitHub Actions.

## [0.1.0] - 2026-08-07

### Added

- Initial autonomy-first `up-to-you` Agent Skill.
- Internal decision-tree and dependency-frontier workflow.
- Agent-owned versus protected decision policy.
- Zero-question default and single-round clarification budget.
- Decision-policy and behavior-example references.
- Behavioral evaluation cases.
- Dependency-free validation script and GitHub Actions workflow.
