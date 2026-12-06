"""Call the Bitcoin number: one price for 00:00 UTC 8 Dec 2026, one sentence why.

The call is built from the 4 December flush, not from a round number:
the market fell from the 3 December close of $52,853 to a $42,000 low,
clearing the leverage. Capitulation bounces retrace about 24% of the
flush range, which lands the price at $44,605 -- just under the
$45,028 close of 5 December, where the bounce stalls. A 4h close under
$42,000 kills the call.
"""

import os

FLUSH_HIGH = 52853      # 3 Dec 2026 close, before the flush
FLUSH_LOW = 42000       # 4 Dec 2026 low, leverage cleared
RETRACE = 0.24          # capitulation bounces retrace ~24% of the flush
# A bounce much weaker than 24% leaves price pinned near the low; a
# bounce much stronger would have to reclaim the 5 Dec close first.
PRIOR_CLOSE = 45028     # 5 Dec 2026 close, the ceiling the bounce stalls under

MOMENT = "00:00 UTC 8 Dec 2026"


def call_price():
    """Flush low plus a 24% retrace of the flush range, rounded to dollars."""
    return round(FLUSH_LOW + RETRACE * (FLUSH_HIGH - FLUSH_LOW))


def entry_text():
    price = call_price()
    flush_range = FLUSH_HIGH - FLUSH_LOW
    reason = (
        "The 4 Dec flush $%s to $%s cleared the leverage; "
        "capitulation bounces retrace ~24%% of the flush: "
        "$%s+0.24x$%s=$%s, stalling under the $%s 5 Dec close. "
        "Invalid below a 4h close under $%s."
        % (
            f"{FLUSH_HIGH:,}",
            f"{FLUSH_LOW:,}",
            f"{FLUSH_LOW:,}",
            f"{flush_range:,}",
            f"{price:,}",
            f"{PRIOR_CLOSE:,}",
            f"{FLUSH_LOW:,}",
        )
    )
    return "Bitcoin $%s at %s. %s" % (f"{price:,}", MOMENT, reason)


def main():
    text = entry_text()
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars, got %d" % len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
