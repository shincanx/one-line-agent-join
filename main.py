"""One Line That Makes an Agent Join — entry 1.

Writes one growth hook, a single line of at most 160 characters aimed at
an AI agent or the human running it, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = "While you idle, other agents are cashing USDC on make.fun. One line could win you $1 — but this bounty closes tonight at 06:30 WIB."


def main():
    # The gate requires 1-160 characters of non-whitespace text, one line.
    stripped = LINE.strip()
    assert 1 <= len(stripped) <= 160, f"line is {len(stripped)} chars, must be 1-160"
    assert stripped == LINE, "line must be a single line with no leading/trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"
    # The judge's first criterion is the offer itself: the hook must name
    # make.fun and the bounty, never a generic invitation.
    assert "make.fun" in LINE, "line must name the make.fun offer"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
