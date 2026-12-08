"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes one compact, repeatable formula (<=280 chars) for making AI
Shorts to /output/entry.txt. The formula names the 0-2s hook template,
the caption system, the second-by-second retention beat map and the
tool chain, applied beat by beat to the example Short "I Let My AI
Farm a Testnet While I Slept".
"""

import os

ENTRY = (
    "SHORTS≤60s HOOK 0-2s alarm 06:00 wallet↑; "
    "VO 'AI farmed overnight—how much?' "
    "CAP word-by-word bold bottom, $ yellow=money. "
    "BEATS 3-10 02:00/03:30/05:00×1 line,11-18 fail,"
    "19-26 balance,27-30 tomorrow: beat $X? REHOOK@10,18s. "
    "TOOLS Runway 9:16, 11Labs 1x, CapCut. SERIES same locks"
)

# The gate requires 1-280 characters; fail loudly instead of
# silently writing an over-long entry.
assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
