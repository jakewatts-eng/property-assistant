import json
from assistant.parsing import parse_budget, parse_bedrooms

def parse_details(json_text):
    try:
        data = json.loads(json_text)
    except json.JSONDecodeError:
        return None
    budget_text = data.get("budget")
    suburb_text = data.get("suburb")
    bedrooms_text = data.get("bedrooms")
    pets_text = data.get("pets")
    if budget_text is None:
        budget = None
    else:
        budget = parse_budget(str(budget_text))
    if not suburb_text:
        suburb = None
    else:
        suburb = str(suburb_text).strip()
    if bedrooms_text is None:
        bedrooms = None
    else:
        bedrooms = parse_bedrooms(str(bedrooms_text))
    if pets_text is True:
        pets_needed = True
    else:
        pets_needed = False
    return {"budget":budget, "suburb":suburb, "bedrooms":bedrooms, "pets":pets_needed}