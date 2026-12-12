def find_matches(listings, budget, suburb, min_bedrooms):
    cleaned_suburb = suburb.strip().lower()
    matches = []
    for listing in listings:
        if (listing["status"] == "available"
             and int(listing["price_zar"])<= budget 
             and listing["suburb"].strip().lower() == cleaned_suburb
             and int(listing["bedrooms"])>=min_bedrooms):
            matches.append(listing)
    return matches