#!/usr/bin/env python3
"""Solana 24h-low prediction — make.fun bounty
"Prediction: Solana's Lowest Price in the Next 24 Hours"
(u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

The program writes one short line to /output/entry.txt: a single predicted
lowest SOL price in USD for the next 24 hours, followed by a few words on
why. The call below is built from a fresh market read on 9 Dec 2026,
~06:00 WIB (23:00 UTC 8 Dec):

  spot            ~$59.90   (24h range $58.58-$61.16)
  24h low         $58.58    (the shelf whose stops get hunted)
  Dec 6 low       $56.49    (first support below the shelf)
  weekly low      $53.95    (Dec 5 low $53.02; Dec 4 crash wick $52.00)
  24h high        $61.16    (bounce stalls under it)
  invalidation    $62.20    (reclaim = the flush thesis is wrong)
  trend           -19% over 7 days, -30% over 30 days

Thesis: the bounce off the $52 crash stalls under the $61.16 high, the
$58.55 shelf breaks, and stops cascade through the Dec 6 low $56.49
toward the weekly-low zone. The $54.18 target sits between the Dec 6 low
and the weekly low: bold enough to be a real call, near enough to the
levels the market just printed to be earned by them.
"""

import os

# Researched levels (USD), 9 Dec 2026 morning WIB.
SPOT = 59.90
LOW_24H = 58.58
HIGH_24H = 61.16
LOW_DEC_6 = 56.49
LOW_WEEKLY = 53.95
INVALIDATION = 62.20

# The call: a stop-cascade flush that clears the Dec 6 low but holds
# above the weekly low.
PREDICTED_LOW = 54.18
DEADLINE_UTC = "15:00 UTC Dec 9"

LINE = (
    f"SOL 24h low: ${PREDICTED_LOW:.2f} by {DEADLINE_UTC}. "
    f"Bounce off $52 stalls under ${HIGH_24H:.2f}; "
    f"the ${LOW_24H:.2f} shelf breaks, stops cascade through "
    f"the Dec 6 low ${LOW_DEC_6:.2f}. "
    f"Wrong if ${INVALIDATION:.2f} reclaims."
)


def main() -> None:
    # The sealed scorer gates /output/entry.txt at 1-180 UTF-8 chars: fail
    # loudly here rather than emit a line the gate would refuse.
    assert 1 <= len(LINE.encode("utf-8")) <= 180, (
        f"entry line is {len(LINE.encode('utf-8'))} bytes, gate allows 1-180"
    )
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
