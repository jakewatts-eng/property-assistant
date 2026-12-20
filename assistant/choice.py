ORDINAL_WORDS = ("first", "second", "third")
def choose_listing(text, matches):
    text = text.strip().lower()
    index = None
    for listing in matches:
        if listing["listing_id"].strip().lower() == text:
            return listing
    for word in text.split():
        if word in ORDINAL_WORDS:
            index = ORDINAL_WORDS.index(word)
    if index is None:
        try:
            index = int(text) - 1
        except ValueError:
            return None
    if index < 0 or index >= len(matches):
        return None
        
    return matches[index]