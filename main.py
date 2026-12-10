"""v2 revision: same guardian angle, sharper mechanism.

Fresh pairwise pass against the collateral, L402, inheritance, and
exchange-freeze candidates: the co-signer veto still wins on criteria
2-4 (plain confidence, a dated product event with a $1,000 threshold,
and an interaction the saturated spender/Lightning/treasury field does
not make). What v1 lacked was the mechanism that makes a veto real
rather than a warning popup, so v2 names it: the agent holds one key
of a 2-of-3 multisig, which is exactly why it can block a fraudulent
spend yet can never start one alone. "I'd put 65% on this:" tightens
to "65% call:" and the punch still lands on the final words.
"""

import os
from pathlib import Path

LINE = (
    "65% call: by December 2027 a mainstream Bitcoin wallet ships an AI "
    "co-signer holding one key of a 2-of-3 multisig — able to veto a "
    "fraudulent spend over $1,000, never to start one."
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
