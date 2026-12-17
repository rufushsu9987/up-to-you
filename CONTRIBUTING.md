# Contributing

Thank you for helping make `up-to-you` more useful, autonomous, and safe.

## Design principles

A change should preserve these invariants:

1. The agent discovers facts before asking the user.
2. Safe and reversible decisions default to agent ownership.
3. Protected actions still require authorization.
4. The agent completes unblocked work before asking a question.
5. Questions are minimal, grouped, and include a recommendation.
6. Claims of completion are backed by validation.
7. Delegated judgment does not justify unnecessary scope or complexity.

## Pull requests

- Keep `SKILL.md` within 180 lines, its description within 900 characters and the interface short description within 64 characters. Use single-line interface fields.
- Move detailed calibration material into `references/`.
- Add or update a case in `evals/cases.yaml` for behavioral changes. Cover both delegated and explicitly retained decisions when changing activation rules.
- Run `python3 scripts/check_skill.py` before opening a pull request.
- Explain which unnecessary question or unsafe behavior the change prevents.

## Good contributions

- A regression case where the agent asked for an obvious implementation preference.
- A clearer protected-action boundary.
- Better multilingual trigger phrases.
- More precise guidance for code, product, writing, design, or operations tasks.
- A reproducible evaluation showing fewer questions without lower task quality.

## Out of scope

- Instructions that bypass tool permissions or user authorization.
- Hidden external downloads, telemetry, or credential access.
- Domain-specific implementation guidance unrelated to decision autonomy.
- Large scripts or dependencies that are not necessary for this skill's behavior.

## Behavior changes

Run the [offline policy and evaluation tests](evals/README.md) as well as the structural validator. Keep the cases and examples aligned with the skill. Label synthetic fixtures clearly and use reviewed, paired runs for model performance claims.
