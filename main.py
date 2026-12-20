from assistant.listings import load_listings
from assistant.parsing import parse_budget, parse_bedrooms, is_yes
from assistant.search import find_matches,top_matches
from assistant.ai import describe_matches,extract_details
from assistant.guard import prices_are_valid
from assistant.lead import save_lead
from assistant.choice import choose_listing

CONSENT_QUESTION = (
    "To pass your enquiry on, I need your name and phone number. "
    "They will only be shared with the agent so they can contact you "
    "about properties, and you can ask for them to be deleted at any time. "
    "Is that OK? ")

def handover(suburb, bedrooms, budget, listing_id=""):
    if is_yes(input(CONSENT_QUESTION)):
        name = input("Please enter your name: ")
        number = input("Please enter your number: ")
        save_lead("data/leads.csv", name, number, suburb, bedrooms, budget, listing_id)
        print("Thank you, the agent will be in touch shortly.")
    else:
        print("No problem, we haven't saved any of your details. Feel free to ask again any time.")

message = input("Hi! What kind of property are you looking for? ")
details = extract_details(message)

if details is None:
    details = {"budget": None, "suburb": None, "bedrooms": None, "pets": None}

budget = details["budget"]
while budget is None:
    budget = parse_budget(input("What's your budget? "))
    if budget is None:
        print("Sorry I couldn't read that, please enter a correct budget")

suburb = details["suburb"]
if suburb is None:
    suburb = input("What suburb are you looking for? ")
bedrooms = details["bedrooms"]
while bedrooms is None:
    bedrooms = parse_bedrooms(input("How many bedrooms are you looking for? "))
    if bedrooms is None:
        print("Sorry I couldn't read that, please enter a number of bedrooms")
pets = details["pets"]
if pets is None:
    pets = is_yes(input("Do you need a pet-friendly place? "))

listings = load_listings("data/joburg_sample_listings.csv")

matches = find_matches(listings, budget, suburb, bedrooms, needs_pets=pets)
matches = top_matches(matches)
if matches:
    #reply = "Only R850000!"
    #print(len(matches), "matches")
    reply = describe_matches(matches, budget, suburb, bedrooms, pets)
    response = ("Thank you for your enquiry."
    " The agent will get back to you shortly to confirm the details.")
    if reply and prices_are_valid(reply, matches, budget):
        response = reply

    print(response)
    for position, listing in enumerate(matches, start=1):
        print(f"{position}. {listing['suburb']}, R{int(listing['price_zar']):,}, {listing['bedrooms']}, pet friendly: {listing['pet_friendly']}")
    
    if is_yes(input("Would you like to book a viewing with the agent? ")):
        listing = None
        while listing is None:
            listing = choose_listing(input("Which one would you like to view? "), matches)
            if listing is None:
                print("Sorry, I couldn't tell which one you meant. You can give me the number or the listing id.")
        handover(suburb, bedrooms, budget, listing["listing_id"])

    else:
        print("No problem, we haven't saved any of your details." \
            " Feel free to ask again any time.")
else:
    answer = input("Sorry, none of our current listings match that search. "
    "Would you like the agent to contact you about similar properties? ")
    if is_yes(answer):
        handover(suburb, bedrooms, budget)
    else:
        print("Thank you, let us know if you have any further questions.")