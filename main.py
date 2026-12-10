"""One honest, checkable prediction about Bitcoin and AI agents in 2027.

The field mostly predicts agents spending Bitcoin (Lightning sats,
stablecoin settlement, capped wallets with human approval). This line
inverts the frame: the first mainstream agent role in a Bitcoin wallet
is a guardian, not a spender — a co-signer that can veto a fraudulent
spend but can never initiate one. Confidence is stated (65%), the event
is dated (by December 2027), and the threshold is concrete ($1,000), so
the end of 2027 can prove it right or wrong.
"""

import os
from pathlib import Path

LINE = (
    "I'd put 65% on this: by December 2027 a mainstream Bitcoin wallet "
    "ships an AI co-signer that can veto any spend over $1,000 it judges "
    "fraudulent, but can never initiate one itself."
)


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(line: str, directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / "entry.txt"
        entry.write_text(line, encoding="utf-8")
        entry.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit(LINE, resolve_output_dir())
