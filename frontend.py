import requests
import re


def main():
    prefix_profile = "https://steamcommunity.com/id/"
    prefix_wishlist = "https://store.steampowered.com/wishlist/id/"
    steam_user = ""

    while True:
        print(
            "Please copy and paste the link to your Steam profile or Steam wishlist (example:"
            " https://steamcommunity.com/id/<username>/ or"
            " https://store.steampowered.com/wishlist/id/<username>/)"
        )
        steam_info = input()
        if steam_info[: len(prefix_profile)] == prefix_profile:
            steam_user = steam_info[len(prefix_profile) :]
            break
        elif steam_info[: len(prefix_wishlist)] == prefix_wishlist:
            steam_user = steam_info[len(prefix_wishlist) :]
            break
        else:
            print("malformed input\n")

    URL = prefix_wishlist + steam_user

    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)"
            " Chrome/151.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(URL, headers=HEADERS, timeout=90)
    response.raise_for_status()
    html = response.text

    games = re.findall(
        r'<a[^>]*href="https://store\.steampowered\.com/app/\d+/[^"]*"[^>]*>([^<]+)</a>',
        html,
    )
    print(games)


if __name__ == "__main__":
    main()
