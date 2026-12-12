import csv

with open("data/listings.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    listings = list(reader)

print(f"Loaded {len(listings)} listings")
for listing in listings:
    print(f"{listing['listing_id']}: {listing['bedrooms']}-bed {listing['property_type']} in {listing['suburb']}, R{int(listing['price_zar']):,} ({listing['status']})")