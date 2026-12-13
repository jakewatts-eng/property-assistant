from assistant.listings import load_listings
from assistant.search import find_matches
from assistant.ai import build_prompt
#from assistant.ai import describe_matches
listings = load_listings("data/listings.csv")
for listing in listings:
    print(listing["suburb"])



#listings = load_listings("data/listings.csv")
#matches = find_matches(listings, 1100000, "Hatfield", 2)
#print(describe_matches(matches, 1100000, "Hatfield", 2))