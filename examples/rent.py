"""What do 2-bed properties rent for against what they sell for?

    python3 rent.py NG7
    python3 rent.py NG7 3    3-beds
"""

import sys
from statistics import median

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]
beds = int(sys.argv[2]) if len(sys.argv) > 2 else 2

to_let = list(flip.rows("/listings", district=district, type="rent", status="to_let", bedrooms_min=beds, bedrooms_max=beds))
for_sale = list(flip.rows("/listings", district=district, type="sale", status="for_sale", bedrooms_min=beds, bedrooms_max=beds))

for title, homes in ((f"{beds}-bed properties to rent in {district}", to_let), (f"{beds}-bed properties for sale in {district}", for_sale)):
    print(f"{title}: {len(homes)}")
    for row in sorted(homes, key=lambda row: row["price_gbp"]):
        print(f"  {flip.price(row):>18}  {flip.where(row)}")
    print()

if to_let and for_sale:
    rent, asked = median(row["price_gbp"] for row in to_let), median(row["price_gbp"] for row in for_sale)
    print(f"The middle rent is {flip.pounds(round(rent))} a month and the middle asking price is {flip.pounds(round(asked))}.")
    print(f"That is a gross yield of {rent * 12 / asked:.1%} on the asking price.\n")
print(f"That cost {flip.cost()}.")
