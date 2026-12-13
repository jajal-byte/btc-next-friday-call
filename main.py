"""Call $44,900 as crowded Binance perp longs face Friday ETF outflows.
The $46,450 loss level is the liquidation trigger, with $75M of long
liquidations adding downside pressure if the bounce fails.
"""

import os
from pathlib import Path

entry = "$44,900 Friday Dec 18: 68% of Binance accounts long a perp-led bounce while IBIT/FBTC shed $197M Friday; losing $46,450 fires $75M of long liquidations."
assert 1 <= len(entry) <= 160

output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry, encoding="utf-8")
