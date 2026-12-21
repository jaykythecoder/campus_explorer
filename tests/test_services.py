import json
from pathlib import Path

from services import normalize_users, filter_users

FIXTURE = Path(__file__).parent / "fixtures" / "users.json"


def load_users():
    with open(FIXTURE, encoding="utf-8") as file:
        raw = json.load(file)
    return normalize_users(raw)


def test_search_is_case_insensitive():
    users = load_users()
    result = filter_users(users, "LEANNE", "")
    assert len(result) == 1
    assert result[0]["name"] == "Leanne Graham"


def test_unknown_city_returns_no_users():
    users = load_users()
    result = filter_users(users, "", "Nowhere")
    assert result == []


def test_missing_address_gives_unknown_city():
    users = load_users()
    no_address_user = users[-1]
    assert no_address_user["city"] == "Unknown"