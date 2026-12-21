from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json

LINE = "=" * 52
THIN = "-" * 52


def show_header():
    print(LINE)
    print("   CAMPUS INFORMATION EXPLORER")
    print("   Search fictional users by name or city")
    print(LINE)


def show_results(matches):
    count = len(matches)
    word = "match" if count == 1 else "matches"
    print()
    print(f"{count} {word} found")
    print(THIN)
    print(f"{'ID':<4} {'Name':<24} {'City':<20}")
    print(THIN)
    for user in matches:
        print(f"{str(user['id']):<4} {str(user['name']):<24} {str(user['city']):<20}")
    print(THIN)


def offer_save(matches):
    answer = input("Save these results to JSON? (y/n): ")
    if answer.strip().casefold() == "y":
        try:
            save_json(matches, "output/results.json")
            print("Saved to output/results.json")
        except OSError:
            print("Could not save the file. Check the path and try again.")


def main():
    show_header()
    print("Loading users...")

    try:
        raw = fetch_users()
    except (ConnectionError, ValueError) as error:
        print(f"\nError: {error}")
        return

    users = normalize_users(raw)
    print(f"Loaded {len(users)} users.\n")

    while True:
        name = input("Name to search (press Enter to skip): ")
        city = input("City to search (press Enter to skip): ")

        matches = filter_users(users, name, city)

        if len(matches) == 0:
            print("\nNo matches found. Try a different search.")
        else:
            show_results(matches)
            offer_save(matches)

        again = input("\nSearch again? (y/n): ")
        if again.strip().casefold() != "y":
            break

    print("\nGoodbye!")


if __name__ == "__main__":
    main()