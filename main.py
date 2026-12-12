import csv

def find_matches(listings, budget, suburb, min_bedrooms):
    matches = []
    for listing in listings:
        if listing["status"] == "available" and int(listing["price_zar"])<= budget and listing["suburb"] == suburb and int(listing["bedrooms"])>=min_bedrooms:
            matches.append(listing)
    return matches

with open("data/listings.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    listings = list(reader)

print(f"Loaded {len(listings)} listings")
count = 0
for listing in listings:
    if listing["status"] == "available":
        print(f"{listing['listing_id']}: {listing['bedrooms']}-bed {listing['property_type']} in {listing['suburb']}, R{int(listing['price_zar']):,} ({listing['status']})")
        count += 1
print(f"{count} available")

results = find_matches(listings, 1100000, "Hatfield", 2)
print(len(results))   # should be 2 (FAKE-001 and FAKE-010)

results = find_matches(listings, 2000000, "Brooklyn", 3)
print(len(results))   # should be 1 (FAKE-004)

results = find_matches(listings, 1000000, "Waterkloof", 1)
print(len(results))   # should be 0