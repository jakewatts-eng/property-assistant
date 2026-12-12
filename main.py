import csv

with open("data/listings.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    listings = list(reader)

print(f"Loaded {len(listings)} listings")
print(listings[0])  # Print the first listing to verify the data