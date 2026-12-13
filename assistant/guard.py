import re

PRICE_PATTERN = r"R\s?(\d{1,3}(?:[, ]\d{3})+|\d+)"

def find_prices(text):
    found = re.findall(PRICE_PATTERN, text)
    return [int(p.replace(",","").replace(" ","")) for p in found]

def prices_are_valid(reply, matches, budget):
    allowed = [budget]
    for listing in matches:
        allowed.append(int(listing["price_zar"]))

    for  price in find_prices(reply):
        if price not in allowed:
            return False
        return True
