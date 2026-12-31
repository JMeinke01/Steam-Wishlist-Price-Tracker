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
            xml = requests.get(IDURL, HEADERS, timeout=30).text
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


if __name__ == "__main__":
    main()
