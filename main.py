from assistant.listings import load_listings
from assistant.parsing import parse_budget
from assistant.search import find_matches
from assistant.ai import describe_matches
from assistant.guard import prices_are_valid

budget = None
while budget is None:
    budget = parse_budget(input("What's your budget? "))
    if budget is None:
        print("Sorry i couldn't read that, please enter a correct budget")

suburb = input("What suburb are you looking for? ")
bedrooms = int(input("How many bedrooms are you looking for? "))

listings = load_listings("data/listings.csv")

matches = find_matches(listings, budget, suburb, bedrooms)
reply = "Only R850000!"
print(len(matches), "matches")
#reply = describe_matches(matches, budget, suburb, bedrooms)
response = "Thank you for your enquiry. The agent will get back to you shortly to confirm the details."
if reply and prices_are_valid(reply, matches, budget):
    response = reply

print(response)