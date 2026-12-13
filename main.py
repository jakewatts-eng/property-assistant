from assistant.listings import load_listings
from assistant.parsing import parse_budget
from assistant.search import find_matches
from assistant.ai import describe_matches
from assistant.guard import prices_are_valid

budget = parse_budget("R1,1mil")
suburb = "Hatfield"
bedrooms = 2

listings = load_listings("data/listings.csv")

matches = find_matches(listings, budget, suburb, bedrooms)
#reply = "Only R850000!"
reply = describe_matches(matches, budget, suburb, bedrooms)
response = "Thank you for your enquiry. I'd like the agent to confirm the details"
if reply and prices_are_valid(reply, matches, budget):
    response = reply

print(response)