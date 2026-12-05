import requests
import pandas as pd
import time
from datetime import date

HEADERS = {"x-api-version": "2"}
BASE = "https://api.ratings.food.gov.uk"


def get_councils():
    """Return a table of all UK councils."""
    r = requests.get(f"{BASE}/Authorities", headers=HEADERS)
    return pd.json_normalize(r.json()["authorities"])


def get_council_businesses(la_id):
    """Return all businesses for one council, page by page."""
    pages = []
    page = 1
    while True:
        url = f"{BASE}/Establishments?localAuthorityId={la_id}&pageSize=5000&pageNumber={page}"
        r = requests.get(url, headers=HEADERS)
        businesses = r.json()["establishments"]
        if len(businesses) == 0:
            break
        pages.append(pd.json_normalize(businesses))
        page += 1
        time.sleep(1)
    if pages:
        return pd.concat(pages, ignore_index=True)
    return pd.DataFrame()


def main():
    councils = get_councils()
    print(len(councils), "councils found")

    all_data = []
    for i, row in councils.iterrows():
        try:
            df = get_council_businesses(row["LocalAuthorityId"])
            all_data.append(df)
            print(f"{i+1}/{len(councils)} {row['Name']}: {len(df)} businesses")
        except Exception as e:
            print(f"Failed: {row['Name']} ({e})")
        time.sleep(1)

    uk = pd.concat(all_data, ignore_index=True)
    uk["snapshot_date"] = date.today().isoformat()

    filename = f"data/uk_snapshot_{date.today().isoformat()}.csv"
    uk.to_csv(filename, index=False)
    print("Saved", len(uk), "businesses to", filename)


if __name__ == "__main__":
    main()