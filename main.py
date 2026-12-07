"""Christmas Day Bitcoin Call: write the forecast to /output/entry.txt."""
import os

def setup_paragraph():
    """Context: the washout and what triggered it."""
    return (
        "Bitcoin trades $47,000 on 7 Dec, two days after a washout to $40,953, its lowest since January 2024. "
        "The trigger was fear that AI advances threaten encryption (Reuters, 7 Dec), not a supply or demand change — a narrative shock, and narrative shocks overshoot. "
    )


def tape_paragraph():
    """Evidence: the tape, the flushed leverage, and the month's range."""
    return (
        "The tape agrees: 4 Dec printed a $42,000 low and closed $45,500; 5 Dec closed $43,079; 6 Dec closed $47,201, up 9.6% on the day. "
        "Leverage was flushed in the cascade, so the bounce stands on a cleaner base. "
        "December's range so far: $40,884-$61,500. "
    )


CALL_PRICE = 55000
RANGE_LOW = 45000
RANGE_HIGH = 61500
CONFIDENCE_PCT = 50


def format_call_line():
    """Build the call sentence from the forecast parameters."""
    return (
        f"Call: ${CALL_PRICE:,} on Christmas Day 2026, "
        f"range ${RANGE_LOW:,}-${RANGE_HIGH:,}, "
        f"confidence {CONFIDENCE_PCT}%. "
    )


def call_paragraph():
    """The call itself and what would prove it wrong."""
    return (
        format_call_line()
        + "Wrong if BTC closes under $41,000 before 20 Dec — a failed retest means fear, not the flush, is driving price — or if a credible encryption break is demonstrated."
    )


ENTRY = setup_paragraph() + tape_paragraph() + call_paragraph()

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
