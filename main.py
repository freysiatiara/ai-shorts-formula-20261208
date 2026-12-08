"""Best AI Shorts Formula entry.

Writes the formula text (the pairwise-winning candidate) to
/output/entry.txt. Standard library only.
"""

import os

FORMULA = (
    "H 0-2s alarm 06:00 close-up, 'My AI farmed while I slept \u2014 balance "
    "moved.' Loop: what broke? CAPS word-by-word bold white bottom, yellow "
    "$/times=proof. BEATS 02:00 claim, 03:30 swap, 05:00 fail, 25s balance+Q. "
    "TOOLS GPT+11Labs+CapCut 9:16. SERIES same hook/caps, new loop daily."
)


def resolve_output_path():
    """Pick the output path: ENTRY_OUTPUT, else an output dir env var,
    else /output/entry.txt, else next to this script."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    candidate = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        return candidate
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    text = FORMULA
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text must be non-empty")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry text must be 1-280 characters, got %d" % len(text)
        )
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back check failed: written bytes differ from entry text")


if __name__ == "__main__":
    main()
