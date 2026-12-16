import json
from parsing import parse_budget

def parse_details(json_text):
    try:
        data = json.loads(json_text)
    except json.JSONDecodeError:
        return None
    budget_text = data.get("budget")
    if budget_text is None:
        budget = None
    else:
        budget = parse_budget(budget)
    return {"budget": budget}