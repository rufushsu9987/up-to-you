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

## Install

This is intentionally a single-skill repository with `SKILL.md` at the repository root, so the Skills CLI can discover it without scanning a nested catalog.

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

Use project scope instead by removing `--global`. The `npx -y` and `--yes` flags suppress npm and Skills CLI prompts; `--copy` avoids symlink-related issues in managed workspaces.

Verify the installation:

```bash
npx -y skills@latest list --global

test -f ~/.codex/skills/up-to-you/SKILL.md && echo "Codex: installed"
test -f ~/.claude/skills/up-to-you/SKILL.md && echo "Claude Code: installed"
```

Restart the active agent session after installing so it reloads the available skills.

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
└── cases.yaml
scripts/
└── check_skill.py
```

The root `SKILL.md` is the canonical entry point. Detailed calibration material is loaded from `references/` only when needed.

## Validate

Run the dependency-free validator:

```bash
python3 scripts/check_skill.py
```

The GitHub Actions workflow also runs an official Skills CLI discovery and non-interactive installation smoke test.

## Contributing

Contributions should reduce unnecessary user interaction without weakening safety, correctness, or transparency. Behavioral changes should include or update an evaluation case.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Attribution

This project is inspired by Matt Pocock's MIT-licensed [`grill-me` / `grilling`](https://github.com/mattpocock/skills) decision-tree workflow. `up-to-you` is an independent implementation that changes the core decision-ownership model.

See [NOTICE.md](NOTICE.md).

## License

MIT © 2026 Rufus Hsu
