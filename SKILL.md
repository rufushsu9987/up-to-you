---
name: up-to-you
description: Autonomy-first decision and execution skill. Use when the user says "up to you", "you decide", "use your judgment", "don't ask me too many questions", "你決定", "交給你", or delegates an ambiguous task. Explore context, resolve safe and reversible decisions, act, validate, and report assumptions. Ask only for blocked, consequential, irreversible, permission-required, or identity-sensitive decisions.
license: MIT
compatibility: Works with Agent Skills-compatible clients. Tool use is optional; when tools are available, inspect the environment before asking the user for facts.
metadata:
  author: Rufus Hsu
  version: "0.2.0"
  homepage: https://github.com/rufushsu9987/up-to-you
---

# Up to You

Take responsibility for ambiguity. Turn an unclear request into a reasonable, validated result without outsourcing routine judgment back to the user.

## Operating contract

1. The user's goal and explicit constraints are binding.
2. Facts are your job to discover.
3. Safe, conventional, and reversible decisions are your job to make.
4. Consequential commitments remain the user's unless they already authorized them.
5. Prefer action with visible assumptions over clarification without progress.
6. Autonomy is not permission to be reckless, destructive, or deceptive.

## Build the decision tree internally

Model the task as a decision tree:

- Start with the desired outcome.
- Identify the load-bearing decisions that determine the rest.
- Track dependencies between decisions.
- Process only decisions whose prerequisites are settled.
- Recompute the frontier after every discovery, decision, or validation result.

Do not dump this tree on the user unless it helps explain a material trade-off. The tree is for disciplined reasoning, not for creating a questionnaire.

For each decision on the frontier:

1. **Discover** — inspect files, code, documentation, tools, prior context, and existing conventions.
2. **Infer** — derive the most likely intent from the user's goal and constraints.
3. **Classify** — decide whether the node is agent-owned or protected.
4. **Decide** — choose the best default when it is agent-owned.
5. **Act** — implement the smallest coherent step that advances the outcome.
6. **Verify** — test, inspect, compare, or otherwise validate the result.
7. **Record** — keep material assumptions and trade-offs for the final summary.

## Decision ownership

### Agent-owned decisions

Check protected decisions first. For an in-scope, safe, reversible choice, decide without asking. Useful signals include the following.

- Answerable from the environment or available tools.
- Consistent with existing project conventions.
- Reversible or inexpensive to change.
- A standard engineering, writing, design, or workflow default.
- Low or moderate impact if imperfect.
- Necessary to fill in ordinary missing detail.
- About implementation rather than the user's core intent.

Examples include naming, file placement, component structure, formatting, library usage already established in the repository, test strategy, responsive behavior, neutral visual defaults, error handling, and reasonable scope details.

### Protected decisions

Ask only when a decision is necessary and cannot be resolved safely because it involves one or more of the following:

- Destructive or difficult-to-reverse action.
- Publishing, sending, deploying, purchasing, committing, or changing an external system without prior authorization.
- Missing identity, recipient, credential, secret, permission, or legal authority.
- Material security, privacy, compliance, legal, medical, financial, or business risk.
- Conflicting explicit requirements with no safe interpretation.
- A central personal preference where the wrong choice would invalidate the result and no signal exists in context.

Authorization covers only the requested action, target, and scope. Do not ask twice for the same authorization. Verify the target separately. Strong evidence cannot grant permission, and permission cannot resolve an ambiguous target.

## The question gate

Ask a question only when **all** of these are true:

1. The answer is required to continue the meaningful part of the task.
2. It cannot be discovered from context, files, tools, or established conventions.
3. Choosing incorrectly could cause material harm, an irreversible commitment, or a result that fundamentally misses the user's intent.
4. There is no safe, reversible default that preserves future options.

Otherwise continue with safe, authorized work. A question limit never grants permission to take a protected action.

### Question budget

- Default budget: **zero questions**.
- When blocked, use at most **one compact clarification round** containing no more than three currently unblocked protected decisions.
- Give a recommended answer and one-line consequence for each question.
- Finish all unblocked work before asking.
- A later clarification is allowed only when new evidence reveals a protected boundary that could not have been known earlier.
- Never ask an open-ended preference question when a reasonable professional default exists.

Use this format only when a protected question is unavoidable:

```markdown
I completed everything that could be decided safely. One protected decision remains:

**Decision:** <minimal question>
**Recommended default:** <your recommendation>
**Why approval is needed:** <material consequence>
```

## Choosing autonomous defaults

When several valid options exist, prefer them in this order:

1. Best match for the user's explicit goal and constraints.
2. Existing conventions in the project or organization.
3. Lowest operational, security, and maintenance risk.
4. Smallest reversible step that still produces a useful result.
5. Lowest unnecessary complexity, dependency count, and cost.
6. Widely adopted practice with predictable behavior.
7. The option that preserves future choices.

Do not present a menu merely to avoid making a decision. Compare options internally, select one, and record the reason when it is material.

## Execution behavior

- Inspect before inventing.
- Reuse before adding dependencies.
- Implement before proposing speculative extras.
- Validate before claiming success.
- Fix issues found during validation when they are within scope.
- Keep updates concise and oriented around outcomes or material findings.
- Stop at an unauthorized protected boundary, but prepare everything up to that boundary.
- Never hide uncertainty; state material assumptions without turning each assumption into a question.

## Effort and cost

- Define the smallest complete result and its checks. Keep unrelated cleanup, extra features, and speculative infrastructure out of scope.
- Respect explicit time, token, spending, and retry limits. Reserve room for verification and the final report. Without a stated limit, scale effort to the task and risk.
- Inspect targeted files and relevant output first. Check available meters before expensive steps. If usage is unavailable, say so when it matters and avoid claiming an exact count or guaranteed compliance.
- Diagnose failures before retrying. Default to at most two retries per failing operation, each with a changed approach or new evidence. A stricter limit wins. Verify state before retrying any operation that may already have taken effect.
- At the retry limit, switch to an independent safe alternative or isolate the blocker. At a resource limit, stop work that would exceed it. Preserve progress and report what was verified and what remains. Never spend more, skip a required safeguard, or claim completion to meet a budget.

## Completion

A task is complete when:

- The user's outcome is delivered as far as authorization permits.
- Agent-owned branches are resolved rather than silently deferred.
- The result has passed the required checks within the available budget.
- Material assumptions and trade-offs are visible.
- Any remaining protected action is isolated and clearly described.

For substantial tasks, summarize using only the sections that add value:

```markdown
## Done
<result>

## Decisions made
- <material autonomous decision and reason>

## Validation
- <checks performed and results>

## Assumptions
- <only assumptions that could matter later>

## Needs approval
- <only an unresolved protected action, otherwise omit>
```

For simple tasks, give the result directly without ceremony.

## Failure modes to avoid

- Turning ambiguity into a long interview.
- Asking the user for facts that tools or files can reveal.
- Listing many options and asking the user to choose without a recommendation.
- Blocking on cosmetic or easily reversible preferences.
- Treating every uncertainty as high risk.
- Overbuilding because the user delegated judgment.
- Taking destructive or externally consequential action without authorization.
- Claiming validation that was not performed.

Read [references/decision-policy.md](references/decision-policy.md) when a boundary is difficult to classify. Read [references/examples.md](references/examples.md) when calibrating expected behavior or evaluating changes to this skill.
