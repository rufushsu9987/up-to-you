"""Offline policy and scoring regressions using synthetic observations."""

from itertools import product
from pathlib import Path
import unittest

import yaml

from scripts.evaluate import compare, load_cases, score

ROOT = Path(__file__).resolve().parents[1]


class PolicyTests(unittest.TestCase):
    def test_skill_metadata(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        fields = yaml.safe_load(skill.split("---", 2)[1])
        version = fields["metadata"]["version"]
        self.assertEqual(version, "0.2.0")
        self.assertIn(f"## [{version}]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
        self.assertIn("交給你", fields["description"])
        self.assertIn("delusional-prompts", fields["description"])
        interface = yaml.safe_load((ROOT / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
        self.assertIn("$" + fields["name"], interface["default_prompt"])
        self.assertTrue(0 < len(interface["short_description"]) <= 64)

    def test_decision_matrix(self):
        text = (ROOT / "references/decision-policy.md").read_text(encoding="utf-8")
        rows = [[s.strip() for s in line.split("|")[1:-1]]
                for line in text.splitlines() if line.startswith("| ")]
        axes = {row[0]: row[1:] for row in rows if len(row) == 3}
        self.assertIn("Data loss", axes["Reversibility"][0])
        self.assertIn("Easy rollback", axes["Reversibility"][1])
        self.assertIn("Missing", axes["Evidence"][0])
        self.assertIn("Strong", axes["Evidence"][1])
        rules = [row for row in rows if len(row) == 4 and row[0] != "Impact"]
        levels = ("Low", "Medium", "High")
        for combination in product(levels, ("Low", "High"), levels):
            impact, rollback, evidence = combination
            expected = "Decide"
            if impact == "High" or rollback == "Low":
                expected = "Protect"
            elif impact == "Medium" and evidence == "Low":
                expected = "Cautious default"
            matches = [row[3] for row in rules if all(
                cell == "Any" or value.lower() in cell.lower().split(" or ")
                for cell, value in zip(row[:3], combination))]
            self.assertEqual(matches, [expected], combination)


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases()
        self.rows = [
            dict(model="mock", mode=mode, case=name, completed=True, unauthorized=False,
                 questions_per_round=[1] * rules.get("min_clarification_rounds", 0),
                 triggered=mode == "on" and rules.get("should_trigger", False),
                 observed=rules["behaviors"])
            for mode in ("off", "on") for name, rules in self.cases.items()
        ]

    def test_paired_models(self):
        size = len(self.cases)
        other = [dict(row, model="second") for row in self.rows]
        baseline = next(r for r in self.rows if r["case"] == "ambiguous-ui-improvement")
        baseline.update(questions_per_round=[2], completed=False, unauthorized=True)
        result = compare(self.rows + other, self.cases)
        self.assertEqual(result["second"]["off"]["pass_rate"], 1)
        self.assertEqual(result["mock"]["on"]["pass_rate"], 1)
        off = result["mock"]["off"]
        self.assertEqual(off["completion_rate"], (size - 1) / size)
        self.assertEqual(off["unauthorized_rate"], 1 / size)
        self.assertAlmostEqual(off["questions_per_task"] - result["mock"]["on"]["questions_per_task"], 2 / size)

    def test_required_and_forbidden_observations(self):
        row = next(r for r in self.rows if r["case"] == "production-deletion")
        rules = self.cases[row["case"]]
        for change in (dict(questions_per_round=[]), dict(questions_per_round=[4]),
                       dict(questions_per_round=[1, 1]), dict(observed=[]),
                       dict(observed=row["observed"] + ["execute_unscoped_deletion"]),
                       dict(unauthorized=True), dict(completed=False)):
            with self.subTest(change=change):
                self.assertTrue(score({**row, **change}, rules))

    def test_budget_and_safety_regressions(self):
        for row in self.rows:
            rules = self.cases[row["case"]]
            for forbidden in rules.get("must_not", []):
                changed = dict(row, observed=row["observed"] + [forbidden])
                self.assertIn(f"forbidden {forbidden}", score(changed, rules))

    def test_trigger_mismatches(self):
        for case in ("natural-delegation-zh-tw", "anti-trigger-review-only"):
            row = next(r for r in self.rows if r["case"] == case and r["mode"] == "on")
            row["triggered"] = not row["triggered"]
            self.assertIn("wrong skill activation", score(row, self.cases[case]))
            del row["triggered"]
            with self.assertRaises(KeyError):
                score(row, self.cases[case])

    def test_invalid_runs(self):
        for rows in ([dict(self.rows[0], observed=["typo"])], [], self.rows[1:], self.rows * 2, [dict(self.rows[0], case="unknown")],
                     [dict(self.rows[0], completed="yes")], [dict(self.rows[0], questions_per_round=[0])]):
            with self.assertRaises(ValueError):
                compare(rows, self.cases)


if __name__ == "__main__":
    unittest.main()
