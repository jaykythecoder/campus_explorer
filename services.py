def normalize_users(raw_records):
    users = []
    for record in raw_records:
        address = record.get("address")
        city = "Unknown"
        if isinstance(address, dict):
            city = address.get("city") or "Unknown"

        company = record.get("company")
        company_name = "Unknown"
        if isinstance(company, dict):
            company_name = company.get("name") or "Unknown"

        users.append({
            "id": record.get("id"),
            "name": record.get("name"),
            "email": record.get("email"),
            "city": city,
            "company": company_name,
        })
    return users
def filter_users(users, search_text, city):
    search_text = search_text.casefold().strip()
    city = city.casefold().strip()

    results = []
    for user in users:
        name_ok = search_text in (user["name"] or "").casefold()
        city_ok = city in (user["city"] or "").casefold()
        if name_ok and city_ok:
            results.append(user)
    return results

if __name__ == "__main__":
    import json
    with open("tests/fixtures/users.json", encoding="utf-8") as f:
        raw = json.load(f)
    users = normalize_users(raw)
    print(len(filter_users(users, "leanne", "")))
    print(len(filter_users(users, "", "Nowhere")))
    print(len(filter_users(users, "", "")))
    print(users[-1]["city"])
