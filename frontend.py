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
    steam_wishlist = prefix_wishlist + steam_user


if __name__ == "__main__":
    main()
