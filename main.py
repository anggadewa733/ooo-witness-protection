"""The Funniest One-Line Out-of-Office Auto-Reply — make.fun entry.

One line, at most 200 characters. The joke is an escalation already
in motion: the auto-reply confesses witness protection, then reveals
urgent mail auto-forwards to Agent Ruiz — so sending this email has
just told a federal agent where you live. The reader is the punchline.
"""

import os
from pathlib import Path

ENTRY = (
    "Out of office in witness protection; urgent mail auto-forwards "
    "to Agent Ruiz, who now knows where you live."
)

MAX_CHARS = 200
# Open one-liner band: 50-65% of the cap.
MIN_BAND = 100
MAX_BAND = 130
PERSONA_TERMS = ("out of office", "urgent", "auto-forwards", "inbox", "away")


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert MIN_BAND <= len(entry) <= MAX_BAND, (
        f"{len(entry)} chars outside {MIN_BAND}-{MAX_BAND} band"
    )
    lowered = entry.lower()
    hits = [term for term in PERSONA_TERMS if term in lowered]
    assert len(hits) >= 2, f"only {len(hits)} persona terms: {hits}"
    # Named human + specific cause carry the setup.
    assert "Agent Ruiz" in entry, "named human missing"
    assert "witness protection" in lowered, "specific cause missing"
    # Ending must be a noun-image / verb-action, never abstract/time.
    assert entry.rstrip(".").endswith("live"), "ending beat changed"
    # The second twist implicates the sender; "now" is the timing beat
    # that makes the forwarding feel already done, not hypothetical.
    assert "who now knows where you live" in entry, "reader-twist beat changed"


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
