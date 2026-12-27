# adatka examples

Short code examples for [adatka](https://adatka.hu/en/), an address API for Hungary: address suggestions, address validation and geocoding.

- API documentation: https://adatka.hu/en/api-documentation/ (Hungarian: https://adatka.hu/api-dokumentacio/)
- How Hungarian addresses are written: https://adatka.hu/en/how-to-write-a-hungarian-address/

adatka is in a free beta. During the beta these examples also run without a key, within the limits given in the documentation. You can request a key on the documentation page.

## Suggestions while typing

```bash
curl -sG https://adatka.hu/suggest \
  --data-urlencode "q=szeged tisza lajos krt 2" \
  --data-urlencode "limit=3"
```

The first suggestion is `6720 Szeged, Tisza Lajos körút 2`.

## Checking a list of addresses

```bash
curl -s https://adatka.hu/clean \
  -H "Content-Type: application/json" \
  -d '{"records": ["Szeged, Tisza Lajos krt. 2", "pecs kiraly u 999"]}'
```

`quality_code` is `0` for the first row (the house was found) and `1` for the second: the street exists, the house number was not found.

## Python

```bash
pip install requests
python3 check_addresses.py
```

## What the answer does not say

A missing match is not proof that an address does not exist. Always let people enter an address by hand.

## Data and licence

The code in this repository is under the MIT licence. This does not cover the adatka service or its data: see the [terms](https://adatka.hu/en/legal/terms-of-service.html) and the [sources and licences](https://adatka.hu/en/legal/sources-and-licences.html). Part of the data comes from OpenStreetMap (© OpenStreetMap contributors, ODbL).
