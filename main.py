"""Cold-email subject formula + filled example, under 40 words total."""
import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], [specific problem] at [Company]? "
    "We helped [similar company] get [measurable result] in [timeframe].\n"
    "Example: Maya, checkout abandonment up 18% at Northwind? "
    "We helped ShopCart get $42k back in 14 days.\n"
)

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
