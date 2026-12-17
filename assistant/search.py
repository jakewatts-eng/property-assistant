def find_matches(listings, budget, suburb, min_bedrooms, needs_pets = False):
    cleaned_suburb = suburb.strip().lower()
    matches = []
    for listing in listings:
        if (listing["status"] == "available"
             and int(listing["price_zar"])<= budget 
             and listing["suburb"].strip().lower() == cleaned_suburb
             and int(listing["bedrooms"])>=min_bedrooms
             and (not needs_pets or listing["pet_friendly"].strip().lower() == "yes")):
            matches.append(listing)
    return matches

def by_price(listing):
    return int(listing["price_zar"])

def top_matches(matches, count=3):
    sorted_matches = sorted(matches, key=by_price)
    return sorted_matches[:count]