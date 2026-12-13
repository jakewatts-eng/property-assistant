import csv
import os

def save_lead(path, name, phone, suburb, bedrooms, budget):
    is_new_file = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new_file:
            writer.writerow(["name", "phone","suburb","bedrooms", "budget"])
        writer.writerow([name, phone, suburb, bedrooms, budget])