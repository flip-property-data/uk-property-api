"""What properties have come on since yesterday?

    python3 new.py M14
    python3 new.py M14 200000    for sale under £200,000
"""

import sys
from datetime import timedelta

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]
most = int(sys.argv[2]) if len(sys.argv) > 2 else None
since = flip.today() - timedelta(days=1)

new = [
    row
    for page, _ in flip.changes("/listings/changes", district, since=since)
    for row in page
    if row["version"] == 1
    and flip.day(row["version_at"]) >= since
    and (most is None or row["type"] != "rent" and row["price_gbp"] < most)
]

print(f"New in {district} since {flip.spoken(since)}: {len(new)}\n")
for row in new:
    print(flip.where(row))
    print(f"  {flip.status(row)}, {flip.what(row)}, {flip.price(row)}")
    print(f"  {flip.contact(row)}")
    print(f"  {row['url']}\n")
print(f"That cost {flip.cost()}.")
