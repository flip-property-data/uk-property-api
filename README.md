# Flip

**UK residential property data. Listings and home records, refreshed daily.**

The listings are homes for sale, to rent and at auction across the UK, directly from the agents and auctioneers. Each has its address, price, status and the agent's contact details. A change makes a new version, so you can query a price cut or a sale that fell through. A home record has the address, UPRN, council tax, sale history and energy rating.

[Start a free trial](https://flipproperty.uk/sign-in), no card needed, and [make a key](https://flipproperty.uk/account/keys). Then ask what's for sale in M14 under £200,000:

```bash
export FLIP_KEY=flip_live_...
curl "https://api.flipproperty.uk/v1/listings?district=M14&status=for_sale&price_max_gbp=199999&limit=3" \
  -H "Authorization: Bearer $FLIP_KEY"
```

This is part of the answer, with one of its rows:

```json
{
  "credits": 3,
  "matched": 39,
  "more": true,
  "next_cursor": "-fs-SmpYnUJBM0Y0OGIgqzZBChP_IZ2FxaZp0-UpP56ykD7tpPKXO0uxsngfy1rMdN2MQXsdhLNgyZ4r5vepUJ-ajKKZz7x3Wak3cZnnCeg5yAE",
  "rows": [
    {
      "id": "flip:listing:5L2ETQPQ",
      "version": 1,
      "type": "sale",
      "bedrooms": 2,
      "address": "Carlton Avenue, Rusholme, Manchester, M14 7WL",
      "postcode": "M14 7WL",
      "price_gbp": 160000,
      "status": "for_sale",
      "agent_name": "EweMove Sales & Lettings",
      "agent_phone": "01926 351466",
      "agent_email": "basingstoke@ewemove.com"
    }
  ]
}
```

`matched` is the number of listings that fit, `next_cursor` gets the next page, and `credits` is what the call cost.

The [docs](https://flipproperty.uk/docs) have the other calls, the filters, the columns and the problems. `POST /v1/files` makes a bulk file of the listings or the home records, as gzip JSON Lines.

## Examples

| Question | Run |
| --- | --- |
| What properties have come on in M14 under £200,000 since yesterday? | `python3 new.py M14 200000` |
| Which 3-bed properties in LS6 have been reduced, how many times, and by how much? | `python3 reduced.py LS6 3` |
| What property went under offer in BS3 and is back for sale? | `python3 back_on.py BS3` |
| What properties are at auction in L4, and who do I call? | `python3 auction.py L4` |
| What do 2-bed properties rent for in NG7 against what they sell for? | `python3 rent.py NG7` |
| What did the homes at LS6 2FA sell for, and what are their council tax bands and energy ratings? | `python3 sold.py "LS6 2FA"` |
| Which listings in M14 have changed since I last looked? | `python3 watch.py M14` |
| Can I keep my own copy of the listings in M14? | `python3 sync.py M14` |

They need Python 3.11 and no packages. Clone the repository and run them in [`examples`](examples):

```bash
python3 reduced.py L4 3
```

```text
Peter Road
  3-bed terrace, £150,000, was £160,000
  Reduced once, £10,000 in all. On Flip since 13 December 2026.
  Mags Property, 0151 452 0151, hello@magsproperty.co.uk

...

That cost 89 credits.
```

[`flip.py`](examples/flip.py) is the client that they share. For another language, make a client from [`openapi.json`](openapi.json).

## MCP

Add this address to your MCP client as a remote server, and sign in to Flip:

```text
https://api.flipproperty.uk/mcp
```

It answers the questions above. Flip is in [Claude's directory](https://claude.ai/directory/connectors/flip-property-data), and the [MCP page](https://flipproperty.uk/ai) has the steps for other clients.

## Price

A credit costs £0.001, or less with a larger top-up. One credit gets one version of a listing or of a home record. A count or an answer with no rows also costs 1 credit, and a problem costs nothing.

The trial is 10,000 credits for 14 days, for up to 1,000 rows a day. Trial credits don't cover a bulk file. The [Price page](https://flipproperty.uk/price) has the top-ups.

## Help

If a listing or a home record is wrong, or a call fails, [open an issue](../../issues/new/choose). For your account or a payment, [write to us](https://flipproperty.uk/contact).

Copy the examples as you like, under [MIT-0](LICENSE). The [API Terms](https://flipproperty.uk/api-terms) cover the data. Watch the [releases](../../releases) to hear when the API gains a column or a call.
