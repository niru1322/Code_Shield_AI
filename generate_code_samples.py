"""Generate 500 deterministic synthetic Python samples for pipeline testing."""
from pathlib import Path
import random

OUT = Path("dataset_codes")
OUT.mkdir(exist_ok=True)

for idx in range(1, 501):
    rng = random.Random(idx)
    funcs = rng.randint(1, 12)
    decisions = rng.randint(0, 12)
    loops = rng.randint(0, 5)
    depth = rng.randint(0, 4)
    lines = [f"# Synthetic sample {idx}", "class Sample:", "    def __init__(self, value=0):", "        self.value = value", ""]
    for f in range(funcs):
        lines += [f"def function_{f}(value):", "    result = value"]
        for d in range(decisions // max(1, funcs) + (1 if f < decisions % max(1, funcs) else 0)):
            lines += ["    if result > 0:", "        result -= 1"]
        for lp in range(loops // max(1, funcs) + (1 if f < loops % max(1, funcs) else 0)):
            lines += ["    for item in range(2):", "        result += item"]
        for nest in range(depth):
            lines += ["    " + "    " * nest + "if result >= 0:", "    " + "    " * (nest + 1) + "result += 0"]
        lines += ["    return result", ""]
    (OUT / f"generated_{idx}.py").write_text("\n".join(lines), encoding="utf-8")
print("Created 500 synthetic files in dataset_codes/ (for pipeline testing only).")
