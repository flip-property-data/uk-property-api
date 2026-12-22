"""What property went under offer and is back for sale?

    python3 back_on.py BS3
"""

import sys

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]

for row in flip.rows("/listings", district=district, type="sale", status="for_sale"):
    if row["version"] == 1:
        continue
    history = flip.versions(row)
    agreed = [version for version in history if version["status"] in ("under_offer", "sold_stc")]
    if not agreed:
        continue
    back = next((v for v in history if v["version"] > agreed[-1]["version"] and v["status"] == "for_sale"), None)
    if not back:
        continue
    print(flip.where(row))
    print(f"  {flip.what(row)}, {flip.price(row)}")
    print(f"  {flip.status(agreed[-1])} on {flip.spoken(flip.day(agreed[-1]['version_at']))}.", end=" ")
    print(f"Back on the market on {flip.spoken(flip.day(back['version_at']))}.")
    print(f"  {flip.contact(row)}\n")
print(f"That cost {flip.cost()}.")
