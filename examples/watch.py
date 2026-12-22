"""Which listings have changed since I last looked?

    python3 watch.py M14

Run it each morning. The first run starts from today.
"""

import sys
from datetime import datetime, time
from pathlib import Path

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]
place = Path(f"watch-{district}.cursor")
cursor = place.read_text().strip() if place.exists() else None
last = datetime.fromtimestamp(place.stat().st_mtime) if cursor else datetime.combine(flip.today(), time.min)
last = last.astimezone()


def happened(row):
    if datetime.fromisoformat(row["version_at"]) < last:
        return "Details changed"
    earlier = [] if row["version"] == 1 else [v for v in flip.versions(row) if v["version"] < row["version"]]
    if not earlier:
        return "New"
    before = earlier[-1]
    if row["status"] == "for_sale" and before["status"] in ("under_offer", "sold_stc"):
        return "Back on the market"
    if row["status"] != before["status"]:
        return flip.status(row)
    if row["price_gbp"] < before["price_gbp"]:
        return f"Reduced {flip.pounds(before['price_gbp'] - row['price_gbp'])}, was {flip.pounds(before['price_gbp'])}"
    if row["price_gbp"] > before["price_gbp"]:
        return f"Up {flip.pounds(row['price_gbp'] - before['price_gbp'])}, was {flip.pounds(before['price_gbp'])}"
    return "Details changed"


seen = 0
for page, cursor in flip.changes("/listings/changes", district, since=flip.today(), cursor=cursor):
    for row in page:
        print(f"{happened(row)}: {flip.where(row)}")
        print(f"  {flip.what(row)}, {flip.price(row)}")
        print(f"  {flip.contact(row)}\n")
    place.write_text(cursor)
    seen += len(page)
print(f"{seen} change{'' if seen == 1 else 's'} in {district}. That cost {flip.cost()}.")
