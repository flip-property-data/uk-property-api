"""What properties are at auction, and who do I call?

    python3 auction.py L4
"""

import sys

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]

for row in flip.rows("/listings", district=district, type="auction", status="for_sale"):
    print(flip.where(row))
    print(f"  {flip.what(row)}, {flip.price(row)}")
    print(f"  {flip.contact(row)}")
    print(f"  {row['url']}\n")
print(f"That cost {flip.cost()}.")
