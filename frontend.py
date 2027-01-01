import requests
import re
import json


def main():
    prefix_profile = "https://steamcommunity.com/id/"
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

    # `games_dict` is a dictionary where game names are the keys and a list of records (platform and price pairs) are the values
    games_dict = {}
    curr_platform = "Steam"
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
            name = item.get("name")

            # Check if the game is purchaseable
            option = item.get("best_purchase_option")
            if option and "formatted_final_price" in option:
                best_price = option["formatted_final_price"]
            else:
                best_price = "Game not currently available"
            if item.get("name"):
                games_dict[name] = [(curr_platform, best_price)]
    # games = list(games_dict.values())
    print(len(games_dict), games_dict)


if __name__ == "__main__":
    main()
