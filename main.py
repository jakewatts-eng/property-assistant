from assistant.listings import load_listings
from assistant.search import find_matches

listings = load_listings("data/listings.csv")
print(f"Loaded {len(listings)} listings")