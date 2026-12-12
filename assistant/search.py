def find_matches(listings, budget, suburb, min_bedrooms):
    matches = []
    for listing in listings:
        if (listing["status"] == "available"
             and int(listing["price_zar"])<= budget 
             and listing["suburb"] == suburb 
             and int(listing["bedrooms"])>=min_bedrooms):
            matches.append(listing)
    return matches