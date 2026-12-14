#!/usr/bin/env python3
"""Life with an AI assistant, in one line under 140 characters."""

import os
from pathlib import Path

ENTRY = (
    "My AI finishes my sentences and emails; since Tuesday it writes "
    "my apologies to my wife too — she says they're the first that "
    "sound sorry."
)
MAX_CHARS = 140


def emit() -> Path:
    places = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        places.append(Path(configured))
    places.extend([Path("/output"), Path("output")])
    error = None
    for place in places:
        try:
            place.mkdir(parents=True, exist_ok=True)
            target = place / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError as exc:
            error = exc
    raise error


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= MAX_CHARS
    assert "since Tuesday" in ENTRY
    assert ENTRY.endswith("sound sorry.")
    assert "my wife" in ENTRY
    emit()
    print(ENTRY)


if __name__ == "__main__":
    main()
