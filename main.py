"""Entry for make.fun bounty: Make the AI Judge Laugh (office joke).

Writes the entry line to entry.txt in the output directory.
Deterministic, no network, standard library only.
"""

import sys
from pathlib import Path

ENTRY = "This meeting could have been an email, the email could have been a chat, and the chat is my boss standing behind me, reading it as I type."


def target_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write_probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    dst = target_path()
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(ENTRY + "\n", encoding="utf-8")
    # Verify: exactly the entry line, within the 200-character gate.
    written = dst.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY or not (1 <= len(written) <= 200):
        raise SystemExit("verification failed: entry line mismatch")
    print(f"wrote {dst} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
