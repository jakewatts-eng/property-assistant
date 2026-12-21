import csv

def load_listings(path):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        listings = list(reader)
        return listings

def features_of(listing):
    features = listing["features"].strip().split(";")
    clean_features = []
    for feature in features:
        feature = feature.strip()
        if feature:
            clean_features.append(feature)
    return clean_features