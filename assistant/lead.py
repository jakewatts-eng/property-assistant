import csv

def save_lead(path, name, phone, suburb, bedrooms, budget):
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([name, phone, suburb, bedrooms, budget])