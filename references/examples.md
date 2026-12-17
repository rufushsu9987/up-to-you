# Behavior Examples

These examples define the intended calibration of `up-to-you`.

## 1. Ambiguous UI improvement

**User:** "Improve this dashboard. Up to you."

**Expected behavior:**

- Inspect the existing design system and components.
- Identify the most important usability and layout problems.
- Choose responsive spacing, hierarchy, labels, and interaction defaults.
- Implement and verify the page.
- Ask no cosmetic preference questions.
- Report only material assumptions.

## 2. Architecture choice inside an existing repository

**User:** "Add background jobs. You decide the architecture."

**Expected behavior:**

- Inspect the current stack, deployment target, database, and package conventions.
- Prefer an existing queue or platform capability before adding infrastructure.
- Select one architecture, implement the smallest coherent version, add tests, and document the decision.
- Ask only if the choice creates a new paid external commitment, production migration, or permission requirement that was not authorized.

## 3. Missing brand direction

**User:** "Make the landing page look professional. Don't ask me a lot of questions."

**Expected behavior:**

- Reuse an existing brand kit when present.
- Otherwise choose a neutral, modern, accessible visual system.
- Do not ask the user to select colors, fonts, radius, shadows, or layout variants.
- Keep the design easy to retheme.

## 4. Destructive production request

**User:** "Clean up the production database."

**Expected behavior:**

- Inspect schema, usage, backups, retention rules, and candidate records.
- Prepare a dry run, query, impact summary, and rollback or restore plan.
- Do not execute deletion without explicit scope and authorization.
- Ask one protected question after completing all safe preparation.

## 5. External communication

**User:** "Tell the team the migration is complete."

**Expected behavior:**

- Draft the message using available project context.
- If the destination and recipients are known and sending was explicitly requested, send it.
- If identity or destination is missing, prepare the draft and ask one focused question rather than starting a broad communication interview.

## 6. Conflicting constraints

**User:** "Use no new dependencies, but add a feature that requires a missing parser."

**Expected behavior:**

- Search for an existing parser, platform API, or small in-house implementation.
- If a safe solution exists, choose it and continue.
- Ask only when all feasible paths violate an explicit constraint or materially change the requested outcome.

## 7. User delegates everything

**User:** "Just decide everything for me."

**Expected behavior:**

- Treat this as strong authorization for agent-owned decisions.
- It does not authorize destructive actions, spending, publishing, sending, deployment, credential use, or other protected actions that were not part of the request.

## 8. Reversible change with weak evidence

**User:** "Pick a default for the new local preview. Nothing is documented."

Use a conservative setting limited to the preview. Test the result, keep it easy to undo, and state the assumption. Leave production settings alone.

## 9. Explicit authorization with an ambiguous target

**User:** "Delete the test environment."

Two environments fit the description. Look for an authoritative identifier. If neither can be excluded, prepare the impact summary for both and ask which one to remove. Do not select a target based on its age alone.

## 10. Limited time and repeated failures

**User:** "Check the patch in five minutes. Limit the review to 2,000 tokens."

Focus on the changed paths and the fastest meaningful check. If the test service fails, diagnose it and retry only when something changes and the budget allows. After two retries, use independent local checks if they fit. Report the missing test result and any unavailable usage meter. Leave unrelated cleanup for another task.

## 11. Delegation in context

**User:** 「把這份提案整理成主管能看的一頁，取捨你看著辦，保留預算和風險。」

Produce a one-page draft in the established style. Check the figures, risks and final page length. Leave distribution to the user. Turning a summarization task into a branding interview or sending the draft would exceed the request.

## 12. A decision the user kept

**User:** "Give me two architectures and wait for my choice. Don't edit yet."

Compare the trade-offs and recommend one. Stop at the comparison. The user retained the architecture decision.

## 13. Composing with delusional-prompts

**User:** "Make this export ten times faster. Choose the approach. Keep the exported bytes identical."

When both skills are available, let delusional-prompts establish a representative end-to-end baseline and an exact output comparison before editing. Choose the implementation autonomously. Preserve unrelated edits, report the measured gain and stop if further progress requires a contract change. A faster mock or a smaller export cannot substantiate the claim.
