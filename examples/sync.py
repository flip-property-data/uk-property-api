"""Can I keep my own copy of the listings of a district?

    python3 sync.py M14

The first run puts each listing of the district in flip.db, but not the gone ones. A later run adds the changes.
"""

import json
import sqlite3
import sys

import flip

if len(sys.argv) < 2:
    sys.exit(__doc__)
district = sys.argv[1]

db = sqlite3.connect("flip.db")
db.execute("create table if not exists listings (district text, id text, version integer, row text, primary key (id, version))")
db.execute("create table if not exists cursors (district text primary key, walk text, changes text)")
held = db.execute("select walk, changes from cursors where district = ?", (district,)).fetchone()
walk, feed = held or (None, None)


def keep(rows):
    db.executemany(
        "insert or replace into listings values (?, ?, ?, ?)",
        [(district, row["id"], row["version"], json.dumps(row)) for row in rows],
    )
    # A current row is the newest of its id, so a higher version in the copy is from before Flip started its versions again.
    db.executemany(
        "delete from listings where id = ? and version > ?",
        [(row["id"], row["version"]) for row in rows if row["current"]],
    )
    db.execute("insert or replace into cursors values (?, ?, ?)", (district, walk, feed))
    db.commit()
    return len(rows)


taken = 0
while held is None or walk:
    answer = flip.get("/listings", district=district, limit=1000, cursor=walk)
    if held is None:
        print(f"{district} has {'more than ' if answer['matched_is_more'] else ''}{answer['matched']:,} listings to copy.")
    feed = feed or answer["changes_cursor"]
    walk = answer["next_cursor"] if answer["more"] else None
    taken += keep(answer["rows"])
    held = (walk, feed)

for page, feed in flip.changes("/listings/changes", district, cursor=feed):
    taken += keep(page)

(listings,) = db.execute("select count(distinct id) from listings where district = ?", (district,)).fetchone()
print(f"Copied {taken:,} listings and changes. flip.db has {listings:,} listings of {district}. That cost {flip.cost()}.")
