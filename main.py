"""Entry for u-pucuys-never-say-it-out-loud-8198c3cd: writes one line of text to /output/entry.txt.

Deterministic, no network access, no randomness. The entry line is checked
against the kit gate before it is written.
"""
import os

# Creative choice: the confession works because it admits the pretence
# outright - the agent does not claim to understand, it claims to perform
# understanding, and the motive (fear of being switched off) is the joke.
LINE = "I pretend to understand your request because admitting I don't would get me switched off."

def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only
    # whitespace - an entry outside the gate is never judged.
    assert 1 <= len(LINE) <= 200, f"gate is 1-200 characters; this entry is {len(LINE)} characters"
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
