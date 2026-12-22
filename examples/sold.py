"""What did the homes at this postcode sell for, and what are their council tax bands and energy ratings?

    python3 sold.py "LS6 2FA"
"""

import sys

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
postcode = sys.argv[1]

for home in flip.rows("/homes", postcode=postcode):
    print(" ".join(filter(None, [home["number_or_name"], home["street"]])))
    for sale in home["sales"] or []:
        print(f"  Sold for {flip.pounds(sale['price_gbp'])} in {sale['sold_on'][:4]}")
    band, charge = home["council_tax_band"], home["council_tax_gbp"]
    if band:
        print(f"  Council tax band {band}" + (f", {flip.pounds(charge)} a year" if charge is not None else ""))
    if home["energy_rating"]:
        print(f"  Energy rating {home['energy_rating']}")
    print()
print(f"That cost {flip.cost()}.")
