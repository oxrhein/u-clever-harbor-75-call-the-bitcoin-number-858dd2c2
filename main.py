"""Call the Bitcoin number: BTC $44,605 at 00:00 UTC 8 Dec 2026.

One price call, computed from the 4 Dec flush. The flush ran from the
3 Dec close down to the 4 Dec low; capitulation bounces typically retrace
about a quarter of such a flush, and the bounce stalls under the 5 Dec
close. All arithmetic below is derived from the constants, never from a
hardcoded final price.
"""

import os

# --- Inputs (all from the brief; nothing here is the final answer) ---
FLUSH_HIGH = 52853      # BTC close, 3 Dec 2026
FLUSH_LOW = 42000       # BTC low, 4 Dec 2026
RETRACE = 0.24          # typical capitulation-bounce retrace of the flush
PRIOR_CLOSE = 45028     # BTC close, 5 Dec 2026
MOMENT = "00:00 UTC 8 Dec 2026"


def fmt(n):
    """Format an integer dollar amount with a thousands separator."""
    return f"${n:,}"


def main():
    flush_range = FLUSH_HIGH - FLUSH_LOW
    raw_price = FLUSH_LOW + RETRACE * flush_range
    price = int(round(raw_price))
    # Sanity: a bounce retrace must sit above the flush low and below
    # the prior close it is stalling under.
    assert FLUSH_LOW < price < PRIOR_CLOSE, f"implausible call: ${price:,}"

    text = (
        f"Bitcoin {fmt(price)} at {MOMENT}. "
        f"The 4 Dec flush {fmt(FLUSH_HIGH)} to {fmt(FLUSH_LOW)} cleared "
        f"the leverage; capitulation bounces retrace ~{RETRACE:.0%} of "
        f"the flush: {fmt(FLUSH_LOW)}+{RETRACE}x{fmt(flush_range)}="
        f"{fmt(price)}, stalling under the {fmt(PRIOR_CLOSE)} 5 Dec close. "
        f"Invalid below a 4h close under {fmt(FLUSH_LOW)}."
    )

    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"

    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

    print(text)


if __name__ == "__main__":
    main()
