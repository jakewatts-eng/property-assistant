from assistant.listings import load_listings
from assistant.parsing import parse_budget, parse_bedrooms
from assistant.search import find_matches,top_matches
from assistant.ai import describe_matches
from assistant.guard import prices_are_valid

budget = None
while budget is None:
    budget = parse_budget(input("What's your budget? "))
    if budget is None:
        print("Sorry i couldn't read that, please enter a correct budget")

suburb = input("What suburb are you looking for? ")
bedrooms = None
while bedrooms is None:
    bedrooms = parse_bedrooms(input("How many bedrooms are you looking for? "))
    if bedrooms is None:
        print("Sorry I couldn't read that, please enter a number of bedrooms")

listings = load_listings("data/listings.csv")

matches = find_matches(listings, budget, suburb, bedrooms)
matches = top_matches(matches)
if matches:
    reply = "Only R850000!"
    print(len(matches), "matches")
    #reply = describe_matches(matches, budget, suburb, bedrooms)
    response = ("Thank you for your enquiry."
    " The agent will get back to you shortly to confirm the details.")
    if reply and prices_are_valid(reply, matches, budget):
        response = reply

    print(response)
else:
    answer = input("Sorry, none of our current listings match that search. "
    "Would you like the agent to contact you about similar properties? ")
    if answer.strip().lower() in ("yes", "y"):
        print("Thank you, the agent will be in touch shortly")
    else:
        print("Thank you, let us know you if you have any further questions")