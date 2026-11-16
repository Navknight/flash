# Builds our problems from scripts/problems into backend/problems.json.
# Codeforces problems already in the file (slug cf-...) are kept.
#
# Usage: python3 scripts/build_problems.py
import copy
import importlib
import json
import random
import re
from pathlib import Path

from problems.common import INPUT_TEXT, problems, show, write

HIDDEN = 10
MAX_CHARS = 2000
HERE = Path(__file__).parent
OUT = HERE.parent / "backend" / "problems.json"

for file in sorted((HERE / "problems").glob("*.py")):
    if file.stem != "common":
        importlib.import_module(f"problems.{file.stem}")


def describe(p):
    lines = [p["text"], "", "Input", ""]
    lines += [INPUT_TEXT[kind].format(name) for name, kind in p["args"]]
    lines += ["", "Output", "", p["output"], "", "Constraints", ""]
    lines += p["limits"]
    return "\n".join(lines)


def make_test(p, values):
    parts = [write(kind, v) for (_, kind), v in zip(p["args"], values, strict=True)]
    answer = p["solve"](*copy.deepcopy(values))
    return {"input": "\n".join(parts) + "\n", "output": show(answer) + "\n"}


def make_tests(p):
    tests = [make_test(p, values) for values in p["samples"]]
    seen = {t["input"] for t in tests}
    for attempt in range(HIDDEN * 10):
        if len(tests) == len(p["samples"]) + HIDDEN:
            break
        random.seed(f"{p['title']} {attempt}")
        test = make_test(p, p["gen"](attempt % 10))
        small = len(test["input"]) <= MAX_CHARS and len(test["output"]) <= MAX_CHARS
        if small and test["input"] not in seen:
            seen.add(test["input"])
            tests.append(test)
    return tests


def make_problem(p):
    return {
        "slug": re.sub(r"[^a-z0-9]+", "-", p["title"].lower()).strip("-"),
        "title": p["title"],
        "difficulty": p["difficulty"],
        "description": describe(p),
        "samples": len(p["samples"]),
        "tests": make_tests(p),
    }


if __name__ == "__main__":
    kept = [p for p in json.loads(OUT.read_text()) if p["slug"].startswith("cf-")]
    built = [make_problem(p) for p in problems]
    OUT.write_text(json.dumps(kept + built, indent=2, ensure_ascii=False) + "\n")
    print(f"kept {len(kept)}, built {len(built)}")
