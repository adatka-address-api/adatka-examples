"""Check Hungarian addresses with the adatka API: https://adatka.hu/en/api-documentation/"""
import os

import requests

API = "https://adatka.hu"
KEY = os.environ.get("ADATKA_KEY")  # optional during the beta


def check(addresses):
    headers = {"Authorization": "Bearer " + KEY} if KEY else {}
    response = requests.post(API + "/clean", json={"records": addresses}, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()["results"]


if __name__ == "__main__":
    for row in check(["Szeged, Tisza Lajos krt. 2", "pecs kiraly u 999"]):
        meta = row["meta"]
        print(row["input"], "->", row["postal_code"], row["settlement"], row["street"], row["house_number"],
              "| quality_code:", meta["quality_code"])
