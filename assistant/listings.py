import csv

def load_listings(path):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        listings = list(reader)
        return listings