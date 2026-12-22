"""Which properties have been reduced, how many times, and by how much?

    python3 reduced.py LS6
    python3 reduced.py LS6 3    3-beds
"""

import sys

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]
beds = int(sys.argv[2]) if len(sys.argv) > 2 else None

for_sale = flip.rows("/listings", district=district, type="sale", status="for_sale", bedrooms_min=beds, bedrooms_max=beds)
for row in for_sale:
    if row["version"] == 1:
        continue
    history = flip.versions(row)
    prices = [version["price_gbp"] for version in history]
    cuts = [was - now for was, now in zip(prices, prices[1:]) if now < was]
    if not cuts:
        continue
    times = {1: "once", 2: "twice"}.get(len(cuts), f"{len(cuts)} times")
    print(flip.where(row))
    print(f"  {flip.what(row)}, {flip.price(row)}, was {flip.pounds(max(prices))}")
    print(f"  Reduced {times}, {flip.pounds(sum(cuts))} in all. On Flip since {flip.spoken(flip.day(history[0]['version_at']))}.")
    print(f"  {flip.contact(row)}\n")
print(f"That cost {flip.cost()}.")
