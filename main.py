"""One-line out-of-office auto-reply for make.fun.

The humour works backwards. A normal OOO says where the mail goes;
this one says where the sender is hiding, then quietly reroutes
urgent messages to the handler. By the final clause the person who
sent the email is the one who has been exposed.
"""

import os
from pathlib import Path

# 107 characters: comfortably inside the 200 cap, long enough for
# setup, escalation, and a consequence that lands on the reader.
ENTRY = (
    "Out of office in witness protection; urgent mail auto-forwards "
    "to Agent Ruiz, who now knows where you live."
)

CAP = 200
BAND = (100, 130)  # open one-liner target: roughly half to two-thirds
PERSONA_VOCAB = ("out of office", "urgent", "auto-forwards", "inbox", "away")


def validate(text: str) -> None:
    """Fail loudly if the line drifts from the winning shape."""
    assert "\n" not in text, "must stay a single line"
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    low, high = BAND
    assert low <= len(text) <= high, f"{len(text)} chars outside {low}-{high}"
    folded = text.lower()
    found = [word for word in PERSONA_VOCAB if word in folded]
    assert len(found) >= 2, f"persona vocab too thin: {found}"
    # Concrete anchors: a named handler and a named reason for absence.
    assert "Agent Ruiz" in text, "handler name dropped"
    assert "witness protection" in folded, "absence cause dropped"
    # Close on an action the reader cannot undo, not an abstraction.
    assert text.rstrip(".").endswith("live"), "closing beat altered"
    assert "who now knows where you live" in text, "reader twist altered"
    # Semicolon splits confession from consequence; keep that hinge.
    assert "; urgent mail" in text, "escalation hinge altered"


def emit() -> Path:
    validate(ENTRY)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    written = emit()
    print(f"wrote {len(ENTRY)} chars to {written}")
