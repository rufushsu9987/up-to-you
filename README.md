# up-to-you

> **Stop interviewing. Start deciding.**

`up-to-you` is an autonomy-first Agent Skill for people who want a capable agent to use judgment instead of returning every ambiguity as another question.

It keeps the disciplined parts of a decision-tree workflow—dependency ordering, context exploration, explicit assumptions, and validation—but changes decision ownership:

> **Facts are the agent's job. Reversible decisions are the agent's job. Consequential commitments remain the user's.**

[繁體中文說明](README.zh-TW.md)

## Why

Some tasks need deep collaborative interrogation. Others need delegation.

`grill-me` is excellent when you want to personally settle every important branch before implementation. `up-to-you` is for the opposite moment: you have already delegated the work and expect the agent to resolve ordinary uncertainty itself.

| | `grill-me` / `grilling` | `up-to-you` |
|---|---|---|
| Primary goal | Stress-test the user's thinking | Exercise the agent's judgment |
| Decision owner | User | Agent for safe and reversible choices |
| Default interaction | Repeated decision rounds | Zero-question default |
| Facts from code/tools | Agent discovers them | Agent discovers them |
| High-risk boundary | Wait for user confirmation | Prepare safe work, then ask once |
| Typical output | Shared plan before action | Validated result plus assumptions |

They are complementary skills, not replacements for one another.

## How it works

```mermaid
flowchart LR
    A[User goal] --> B[Context scan]
    B --> C[Internal decision tree]
    C --> D{Decision class}
    D -->|Discoverable fact| E[Inspect tools and files]
    D -->|Safe and reversible| F[Choose and act]
    D -->|Protected boundary| G[Prepare safe work and ask once]
    E --> C
    F --> H[Validate]
    H --> C
    C -->|No unresolved branches| I[Result and decision log]
```

The skill uses a strict question gate. It asks only when the answer is necessary, cannot be discovered, could materially harm the outcome, and has no safe reversible default.

## Decisions and cost in v0.2.0

Check authorization, scope and target before applying the [decision matrix](references/decision-policy.md). High reversibility means easy rollback. Strong evidence supports a choice but cannot expand permission.

The agent respects time, token, spending and retry limits and reserves capacity for verification. Each failed operation gets at most two retries by default, with new evidence or a changed approach. If a side effect may have occurred, verify its state first. When a limit blocks progress, preserve completed work and report gaps. These instructions guide the agent. Exact metering and hard limits depend on the host.

## When to activate

| Request | Expected response |
|---|---|
| “Choose what to keep and fit the report on one page.” | Preserve required figures and verify the page count. |
| “Compare two options. Wait for my choice.” | Compare the options and leave the choice open. |
| “What do you think of this PR?” | Review the change without editing it. |
| “Make the export 10x faster. You choose how. Keep the bytes identical.” | Choose the approach, measure a baseline, verify output and report the measured gain. |

The workflow covers scope and baseline, discovery and success criteria, decision ownership, execution within budget, essential clarification, and verified delivery. Automatic routing depends on the host.

## Combining skills

Use `grill-me` for collaborative questioning. Switch to `up-to-you` when the user delegates choices. For an ambitious engineering target with delegated implementation, [delusional-prompts](https://github.com/rufushsu9987/delusional-prompts) supplies the benchmark, preserved contract and stop conditions. Ordinary delegation keeps its original scope.

## Install

This is intentionally a single-skill repository with `SKILL.md` at the repository root, so the Skills CLI can discover it without scanning a nested catalog.

### Current Codex skill paths

Current Codex local discovery uses `.agents/skills`, not `.codex/skills`:

| Scope | Codex location |
|---|---|
| Repository | `$REPO_ROOT/.agents/skills/<skill>/SKILL.md` |
| User / global | `$HOME/.agents/skills/<skill>/SKILL.md` |
| Administrator | `/etc/codex/skills/<skill>/SKILL.md` |

`$HOME/.codex/config.toml` is still the Codex configuration file, but `$HOME/.codex/skills` is not the current user-skill discovery path. See the [official Codex skills documentation](https://developers.openai.com/codex/build-skills).

### Orca with Codex and Claude Code

Orca runs the agent CLI you selected. Install the skill globally for both agents so every Orca worktree can use it:

```bash
npx -y skills@latest add rufushsu9987/up-to-you \
  --skill up-to-you \
  --global \
  --agent codex \
  --agent claude-code \
  --yes \
  --copy
```

### Codex only

```bash
npx -y skills@latest add rufushsu9987/up-to-you \
  --skill up-to-you \
  --global \
  --agent codex \
  --yes \
  --copy
```

### Claude Code only

```bash
npx -y skills@latest add rufushsu9987/up-to-you \
  --skill up-to-you \
  --global \
  --agent claude-code \
  --yes \
  --copy
```

### Antigravity (`agy`)

```bash
npx -y skills@latest add rufushsu9987/up-to-you --skill up-to-you --global --agent antigravity --yes --copy
```

The global install path is `$HOME/.gemini/config/skills/up-to-you`.

Use project scope instead by removing `--global` and running the command from the repository root. The `npx -y` and `--yes` flags suppress npm and Skills CLI prompts; `--copy` avoids symlink-related issues in managed workspaces.

Verify a global installation:

```bash
npx -y skills@latest list --global

test -f "$HOME/.agents/skills/up-to-you/SKILL.md" \
  && echo "Codex: installed at $HOME/.agents/skills/up-to-you"

test -f "$HOME/.claude/skills/up-to-you/SKILL.md" \
  && echo "Claude Code: installed at $HOME/.claude/skills/up-to-you"
```

For a project-scoped Codex install, verify `.agents/skills/up-to-you/SKILL.md` from the repository root.

Codex detects skill changes automatically. In Codex CLI or the IDE extension, run `/skills` or type `$up-to-you` to verify that it is available. Restart Codex only if the new skill does not appear.

## Use

Invoke it naturally:

```text
Use up-to-you and improve this dashboard. Keep the existing stack and don't ask unless you are truly blocked.
```

```text
Up to you: choose the architecture, implement the feature, test it, and explain the material decisions.
```

```text
交給你決定，把這個功能做完整。可以自行判斷的事情不要問我，只有不可逆或需要授權時再問。
```

## Core behavior

- Builds a dependency-aware decision tree internally.
- Reads code, files, tools, and existing conventions before asking for facts.
- Makes safe, conventional, reversible decisions autonomously.
- Uses the smallest coherent implementation rather than speculative overbuilding.
- Validates before claiming success.
- Batches unavoidable protected questions into one compact clarification round.
- Reports material assumptions and trade-offs after making progress.

## Safety boundary

`up-to-you` minimizes clarification; it does not bypass authorization.

It still stops before unauthorized destructive changes, external publication or sending, production deployment, purchases, identity-sensitive actions, credential use, or other high-impact commitments. The agent should prepare everything safe up to that boundary and ask only for the missing protected decision.

## Repository structure

```text
SKILL.md
agents/
└── openai.yaml
references/
├── decision-policy.md
└── examples.md
evals/
├── README.md
├── cases.yaml
└── test_evaluate.py
scripts/
├── check_skill.py
└── evaluate.py
```

The root `SKILL.md` is the canonical entry point. Detailed calibration material is loaded from `references/` only when needed.

## Validate

Run the dependency-free validator:

```bash
python3 scripts/check_skill.py
```

The [evaluation guide](evals/README.md) covers 20 paired cases, mean questions per task, completion, unauthorized actions and pass rates by model. Offline scoring tests use synthetic records. Measuring model behavior requires reviewed runs.

The GitHub Actions workflow runs Skills CLI discovery plus project-scoped and global Codex installation smoke tests. The global test asserts the current `$HOME/.agents/skills` location and rejects the legacy `$HOME/.codex/skills` path.

## Contributing

Contributions should reduce unnecessary user interaction without weakening safety, correctness, or transparency. Behavioral changes should include or update an evaluation case.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Attribution

This project is inspired by Matt Pocock's MIT-licensed [`grill-me` / `grilling`](https://github.com/mattpocock/skills) decision-tree workflow. `up-to-you` is an independent implementation that changes the core decision-ownership model.

See [NOTICE.md](NOTICE.md).

## License

MIT © 2026 Rufus Hsu
