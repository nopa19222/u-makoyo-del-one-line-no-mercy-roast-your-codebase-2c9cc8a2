# One Line, No Mercy: Roast Your Codebase (u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
# Writes one roast line, at most 180 chars, to /output/entry.txt.
# Gate (RULES.txt): entry.txt must be UTF-8 text of 1-180 chars, not only whitespace.
import os

LINE = "This codebase has 47 utils folders and not one of them contains a single utility — just the fossilized remains of every developer who gave up and wrote their own."

# Gate: 1-180 chars, non-blank (RULES.txt).
assert LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, gate is 1-180 (RULES.txt: 1 to 180 characters)"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
