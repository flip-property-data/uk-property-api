"""Which listings have changed since I last looked?

    python3 watch.py M14

Run it each morning. The first run starts from today.
"""

import sys
from pathlib import Path

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]
place = Path(f"watch-{district}.cursor")
cursor = place.read_text().strip() if place.exists() else None


def happened(row):
    change, before = row["change"], row["previous_price_gbp"]
    if change == "new":
        return "New"
    if change == "found":
        return "Already listed"
    if change == "back":
        return "Back on the market"
    if change != "price":
        return flip.status(row)
    if row["price_gbp"] < before:
        return f"Reduced {flip.pounds(before - row['price_gbp'])}, was {flip.pounds(before)}"
    return f"Up {flip.pounds(row['price_gbp'] - before)}, was {flip.pounds(before)}"


seen = 0
for page, cursor in flip.changes("/listings/changes", district, since=flip.today(), cursor=cursor):
    for row in page:
        print(f"{happened(row)}: {flip.where(row)}")
        print(f"  {flip.what(row)}, {flip.price(row)}")
        print(f"  {flip.contact(row)}\n")
    place.write_text(cursor)
    seen += len(page)
print(f"{seen} change{'' if seen == 1 else 's'} in {district}. That cost {flip.cost()}.")
