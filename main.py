"""A tiny bedtime bargain, sealed before the snooze button wakes up.

The alarm gets its say, the sleeper gets five borrowed minutes, and
ten o'clock gets promoted -- at least on paper -- to a real bedtime.
This script does exactly one job: leave that treaty in entry.txt.
"""

import os
import stat
from pathlib import Path

# The whole negotiation, frozen mid-yawn. Punctuation is load-bearing.
SNOOZE_TREATY = (
    "You ring, I negotiate: five minutes now, "
    "and tonight we pretend 10 p.m. is a real bedtime."
)
TREATY_FILENAME = "entry.txt"
OUTPUT_ENV_KNOB = "MAKEFUN_OUTPUT_DIR"
FALLBACK_LANDING_PAD = "/output"
SHORTEST_ALLOWED_BARGAIN = 1
LONGEST_ALLOWED_BARGAIN = 160


def check_treaty_fits_one_breath(candidate: str) -> str:
    """Refuse anything that is not a single, sensibly sized line."""
    if "\n" in candidate or "\r" in candidate or "\t" in candidate:
        raise ValueError("the bargain must stay on one line, no escapes")
    if candidate != candidate.strip():
        raise ValueError("no pillow-fluff spaces hugging the bargain's edges")
    bargain_length = len(candidate)
    if bargain_length < SHORTEST_ALLOWED_BARGAIN:
        raise ValueError("an empty bargain convinces nobody, not even me")
    if bargain_length > LONGEST_ALLOWED_BARGAIN:
        raise ValueError(f"bargain runs {bargain_length} chars; too chatty")
    # Encoding is part of the deal: prove the text survives UTF-8.
    candidate.encode("utf-8", errors="strict")
    return candidate


def pick_landing_pad() -> Path:
    """Honour the caller's output folder, else use the default pad."""
    requested = os.environ.get(OUTPUT_ENV_KNOB, "").strip()
    chosen = Path(requested) if requested else Path(FALLBACK_LANDING_PAD)
    chosen.mkdir(parents=True, exist_ok=True)
    return chosen


def tuck_treaty_into_place(folder: Path, treaty: str) -> Path:
    """Write the treaty plus its trailing newline, then set 0644."""
    destination = folder / TREATY_FILENAME
    payload = treaty + "\n"
    destination.write_text(payload, encoding="utf-8", newline="\n")
    # rw-r--r-- : readable by the morning crew, writable only by me.
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


def seal_the_bargain() -> Path:
    """Validate, land, and tuck in -- in that order, no shortcuts."""
    approved = check_treaty_fits_one_breath(SNOOZE_TREATY)
    landing_pad = pick_landing_pad()
    return tuck_treaty_into_place(landing_pad, approved)


if __name__ == "__main__":
    sealed_at = seal_the_bargain()
    print(f"bedtime treaty sealed: {len(SNOOZE_TREATY)} chars -> {sealed_at}")
