"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence (19 words) that proves its writer is human:
failing the traffic-light captcha twice, then doubling down on the pole.
"""

ENTRY = "I failed the traffic-light captcha twice because the pole looked like a traffic light, and I stand by that."

assert ENTRY.strip().endswith(".") and ENTRY.count(".") == 1, "entry must be exactly one sentence"
assert 1 <= len(ENTRY.split()) <= 25, "entry must be 1-25 words"
assert len(ENTRY) <= 250, "gate allows at most 250 characters"

try:
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
