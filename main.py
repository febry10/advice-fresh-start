"""Advice for a Fresh Start — make.fun entry.

Writes one line of advice for someone starting over to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The advice is a single, concrete, do-it-tonight action — packing one box
and labelling it "first morning" — so tomorrow begins with something
already done. Warm and specific, not a lecture and not a worn metaphor.

Python standard library only, deterministic, no network access.
"""

import os
import sys

ADVICE = (
    "Pack one box tonight, label it 'first morning,' "
    "and let tomorrow start with something already done."
)


def main() -> int:
    # Validate the line before writing anything.
    if not ADVICE:
        print("error: advice line is empty", file=sys.stderr)
        return 1
    if "\n" in ADVICE or "\r" in ADVICE:
        print("error: advice must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ADVICE) <= 120:
        print(
            "error: advice must be 1-120 characters, got %d" % len(ADVICE),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ADVICE + "\n")

    print("Wrote %d characters to %s" % (len(ADVICE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
