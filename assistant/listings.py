import csv

def load_listings(path):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        listings = list(reader)
        validate_listings(listings)
        return listings

def features_of(listing):
    features = listing["features"].strip().split(";")
    clean_features = []
    for feature in features:
        feature = feature.strip()
        if feature:
            clean_features.append(feature)
    return clean_features

def validate_listings(listings):
    for listing in listings:
        REQUIRED_COLUMNS = ["listing_id", "status", "suburb", "price_zar", "bedrooms", "pet_friendly", "description", "features"]
        for column in REQUIRED_COLUMNS:
            if column not in listing:
                raise ValueError(f"{listing.get('listing_id', 'unknown listing')}: missing column '{column}'")
        try:
            int(listing["price_zar"])
            int(listing["bedrooms"])
        except ValueError:
            raise ValueError(f"{listing['listing_id']}: price_zar and bedrooms must be a whole numbers")
        if listing["status"] not in ["available", "sold", "under offer"]:
            raise ValueError(f"{listing['listing_id']}: status '{listing['status']}' is not recognised")
        if listing['pet_friendly'] not in ["yes", "no"]:
            raise ValueError(f"{listing['listing_id']}: pet_friendly '{listing['pet_friendly']}' is not recognised")