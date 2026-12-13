YES_WORDS = ("yes", "y", "yeah", "yep", "yebo", "ja", "sure", "ok", "okay")

def parse_budget(text):
    clean_text = text.strip().lower()
    clean_text = clean_text.replace("r", "").replace(" ","")
    if clean_text.endswith("m"):
        clean_text = clean_text.removesuffix("m")
        clean_text = clean_text.replace(",", ".") 
        multiplier = 1_000_000
    elif clean_text.endswith("mil"):
        clean_text = clean_text.removesuffix("mil")
        clean_text = clean_text.replace(",", ".") 
        multiplier = 1_000_000
    elif clean_text.endswith("million"):
        clean_text = clean_text.removesuffix("million")
        clean_text = clean_text.replace(",", ".") 
        multiplier = 1_000_000
    elif clean_text.endswith("k"):
        clean_text = clean_text.removesuffix("k")
        clean_text = clean_text.replace(",", ".") 
        multiplier = 1_000
    else:
        multiplier = 1
        clean_text = clean_text.replace(",", "") 

    try:
        return round(float(clean_text)*multiplier)
    except ValueError:
        return None

def parse_bedrooms(text):
    text = text.strip().lower()
    text = text.replace("bedrooms", "").replace("bedroom","")
    try:
        return int(text)
    except ValueError:
        return None

def is_yes(text):
    return text.strip(" .!").lower() in YES_WORDS
