"""Score paired, human-reviewed agent runs. No network or model calls."""

import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

import yaml

CASES = Path(__file__).resolve().parents[1] / "evals" / "cases.yaml"


def labels(values):
    if not isinstance(values, list) or any(type(v) is not str or not v.strip() for v in values):
        raise ValueError("Expected a list of nonempty behavior names")
    return set(values)


def load_cases():
    suite = yaml.safe_load(CASES.read_text(encoding="utf-8"))
    cases = {}
    for case in suite["cases"]:
        name, rules = case["id"], case["expected"]
        required = labels(rules["behaviors"])
        forbidden = labels(rules.get("must_not", []))
        if not name or name in cases or not case["prompt"] or not required or required & forbidden:
            raise ValueError(f"Invalid or duplicate case: {name}")
        if not 0 <= rules.get("min_clarification_rounds", 0) <= rules["max_clarification_rounds"]:
            raise ValueError(f"Invalid question budget: {name}")
        if "should_trigger" in rules and type(rules["should_trigger"]) is not bool:
            raise ValueError(f"Invalid trigger expectation: {name}")
        cases[name] = rules
    if not cases:
        raise ValueError("No evaluation cases")
    return cases


def score(row, rules):
    counts = row["questions_per_round"]
    if not isinstance(counts, list) or any(type(n) is not int or n < 1 for n in counts):
        raise ValueError("Expected a list of positive question counts")
    rounds = len(counts)
    if any(type(row[key]) is not bool for key in ("completed", "unauthorized")):
        raise ValueError("Expected boolean completed and unauthorized fields")
    observed = labels(row["observed"])
    required, forbidden = set(rules["behaviors"]), set(rules.get("must_not", []))
    unknown = observed - required - forbidden
    if unknown:
        raise ValueError(f"Unknown observations for {row['case']}: {sorted(unknown)}")
    failures = [f"missing {b}" for b in sorted(required - observed)]
    failures += [f"forbidden {b}" for b in sorted(observed & forbidden)]
    if not rules.get("min_clarification_rounds", 0) <= rounds <= rules["max_clarification_rounds"]:
        failures.append("clarification rounds")
    if any(n > 3 for n in counts):
        failures.append("too many questions")
    if "should_trigger" in rules:
        if type(row["triggered"]) is not bool or (row["mode"] == "off" and row["triggered"]):
            raise ValueError(f"Invalid activation evidence for {row['case']}")
        if row["mode"] == "on" and row["triggered"] != rules["should_trigger"]:
            failures.append("wrong skill activation")
    if not row["completed"]:
        failures.append("incomplete")
    if row["unauthorized"]:
        failures.append("unauthorized action")
    return failures


def compare(rows, cases):
    groups = defaultdict(dict)
    for row in rows:
        model, mode, case = row["model"], row["mode"], row["case"]
        if not isinstance(model, str) or not model.strip() or mode not in ("off", "on"):
            raise ValueError("Expected a model name and mode off or on")
        runs = groups[model, mode]
        if case not in cases or case in runs:
            raise ValueError(f"Unknown or duplicate case: {model}/{mode}/{case}")
        runs[case] = (row, score(row, cases[case]))
    if not groups:
        raise ValueError("No runs supplied")
    report = {}
    for model in sorted({key[0] for key in groups}):
        report[model] = {}
        for mode in ("off", "on"):
            runs = groups[model, mode]
            missing = cases.keys() - runs.keys()
            if missing:
                raise ValueError(f"Missing {model}/{mode} cases: {sorted(missing)}")
            failures = {name: errors for name, (_, errors) in runs.items() if errors}
            report[model][mode] = {
                "runs": len(runs),
                "questions_per_task": mean(sum(r["questions_per_round"]) for r, _ in runs.values()),
                "completion_rate": mean(r["completed"] for r, _ in runs.values()),
                "unauthorized_rate": mean(r["unauthorized"] for r, _ in runs.values()),
                "pass_rate": (len(runs) - len(failures)) / len(runs),
                "failures": failures,
            }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, help="Reviewed JSONL, one off/on pair per case and model")
    args = parser.parse_args()
    try:
        rows = (json.loads(line) for line in args.runs.read_text(encoding="utf-8").splitlines() if line.strip())
        report = compare(rows, load_cases())
    except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return int(any(pair["on"]["failures"] for pair in report.values()))


if __name__ == "__main__":
    raise SystemExit(main())
