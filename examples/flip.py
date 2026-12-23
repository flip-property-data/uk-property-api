import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime

API = "https://api.flipproperty.uk/v1"
KEY = os.environ.get("FLIP_KEY") or sys.exit(
    "Put your key in FLIP_KEY. You make one at https://flipproperty.uk/account/keys"
)
STATUS = {
    "for_sale": "For sale",
    "under_offer": "Under offer",
    "sold_stc": "Sold STC",
    "sold": "Sold",
    "to_let": "To let",
    "let_agreed": "Let agreed",
    "let": "Let",
    "gone": "Gone",
}
PRICE_KIND = {"guide": "guide ", "offers_over": "offers over "}
KIND = {
    "flat": "flat",
    "detached": "detached",
    "semi_detached": "semi-detached",
    "terraced": "terrace",
    "bungalow": "bungalow",
    "house": "house",
}

spent = 0


def stop(why):
    sys.exit(f"{why}\nThat cost {cost()}." if spent else why)


def get(path, **inputs):
    global spent
    asked = urllib.parse.urlencode({name: value for name, value in inputs.items() if value is not None})
    headers = {"Authorization": f"Bearer {KEY}", "User-Agent": "flip-examples"}
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{API}{path}?{asked}", headers=headers)) as response:
            answer = json.load(response)
    except urllib.error.HTTPError as refused:
        try:
            problem = json.load(refused)
        except json.JSONDecodeError:
            stop(f"Flip answered with status {refused.code}.")
        stop(f"{problem['title']}. {problem['detail']}")
    except urllib.error.URLError as lost:
        stop(f"The call did not reach Flip: {lost.reason}.")
    spent += answer["credits"]
    return answer


def rows(path, **inputs):
    answer = get(path, limit=1000, **inputs)
    yield from answer["rows"]
    while answer["more"]:
        answer = get(path, limit=1000, cursor=answer["next_cursor"], **inputs)
        yield from answer["rows"]


def changes(path, district, since=None, cursor=None):
    while True:
        start = {"cursor": cursor} if cursor else {"since": since}
        answer = get(path, district=district, limit=1000, **start)
        cursor = answer["next_cursor"]
        yield answer["rows"], cursor
        if not answer["more"]:
            return


def versions(listing):
    return list(rows(f"/listings/{listing['id']}/versions"))


def today():
    return date.today()


def day(moment):
    return datetime.fromisoformat(moment).astimezone().date()


def spoken(day):
    return f"{day.day} {day:%B %Y}"


def pounds(amount):
    return f"£{amount:,}"


def price(listing):
    month = " a month" if listing["type"] == "rent" else ""
    return PRICE_KIND.get(listing["price_kind"], "") + pounds(listing["price_gbp"]) + month


def status(listing):
    return STATUS.get(listing["status"], listing["status"].replace("_", " ").capitalize())


def where(listing):
    address, postcode = listing["address"], listing["postcode"]
    if address and postcode and postcode not in address:
        street = address.removesuffix(postcode.split()[0]).rstrip(" ,")
        return f"{street}, {postcode}" if street else postcode
    return address or postcode or f"{listing['latitude']:.5f}, {listing['longitude']:.5f}"


def what(listing):
    beds = f"{listing['bedrooms']}-bed " if listing["bedrooms"] is not None else ""
    return beds + KIND.get(listing["property_type"], "home")


def contact(listing):
    return ", ".join(filter(None, [listing["agent_name"], listing["agent_phone"], listing["agent_email"]]))


def cost():
    return f"{spent:,} credit{'' if spent == 1 else 's'}"
