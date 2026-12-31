import requests
import re
import json


def main():
    prefix_profile = "https://steamcommunity.com/id/"
    # prefix_wishlist = "https://store.steampowered.com/wishlist/id/"
    steam_id = ""
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)"
            " Chrome/151.0.0.0 Safari/537.36"
        )
    }

    while True:
        print(
            "Please copy and paste the link to your Steam profile (example:"
            " https://steamcommunity.com/id/<username>/)"
        )
        steam_info = input()
        if steam_info[: len(prefix_profile)] == prefix_profile:
            IDURL = prefix_profile + steam_info[len(prefix_profile) :]
            if IDURL.endswith("/"):
                IDURL += "?xml=1"
            else:
                IDURL += "/?xml=1"
            xml = requests.get(IDURL, headers=HEADERS, timeout=30).text
            match = re.search(r"<steamID64>(\d+)</steamID64>", xml)
            if match:
                steam_id = match.group(1)
                # print(steam_id64)
                break
        print("malformed input\n")

    request = requests.get(
        "https://api.steampowered.com/IWishlistService/GetWishlist/v1/",
        params={"steamid": steam_id},
        timeout=30,
    )

    items = request.json()["response"]["items"]
    app_ids = [item["appid"] for item in items]
    games_dict = {}
    for i in range(0, len(app_ids), 50):  # chunks of 50 keep the URL short
        payload = {
            "ids": [{"appid": app_id} for app_id in app_ids[i : i + 50]],
            "context": {"country_code": "US", "language": "english", "steam_realm": 1},
            "data_request": {"include_basic_info": True},
        }
        r = requests.get(
            "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/",
            params={"input_json": json.dumps(payload)},
            timeout=30,
        )
        r.raise_for_status()
        for item in r.json()["response"].get("store_items", []):
            if item.get("name"):
                games_dict[item["appid"]] = item["name"]
    games = list(games_dict.values())
    print(len(games), games)


if __name__ == "__main__":
    main()
