from dotenv import load_dotenv
from google import genai
from google.genai import types
from assistant.extract import parse_details
import time

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=60_000))

MODEL = "gemini-3.6-flash"

SYSTEM_RULES = """
You are a friendly assistant for a South African estate agent, replying to a buyer's enquiry on the agent's behalf.
Only use the buyer request and the listings provided below. Never invent properties, prices, sizes, features, dates, people or contact details.
Quote every price exactly as written in the listing, in rand (for example R895,000).
Mention at most 3 listings, one short line each, saying why it suits the buyer. Keep the whole reply under 120 words.
Only answer what the buyer asked about. If something is not in the listings, say the agent can confirm it.
If there are no matching listings, say so politely and offer to pass the buyer's details to the agent, who can let them know when something suitable comes up.
End by offering to book a viewing with the agent.
Use South African English (for example "flat", "estate agent", "suburb"). Be warm and professional. Do not use emoji.
"""

JSON_EXTRACT_RULES = """
You read a buyer's message to a South African estate agent and pull out their search details.
Reply with ONLY a JSON object. No other text, no explanation, no markdown, no code fences.
Use exactly these three keys: "budget", "suburb", "bedrooms".
- budget: the buyer's maximum price, copied as they wrote it, e.g. "R1,4mil" or "950k".
- suburb: the suburb name only, e.g. "Parkhurst".
- bedrooms: the minimum number of bedrooms as a whole number, e.g. 2.
If the buyer does not clearly give one of these, use null for that key. Never guess.
Always include all three keys.
Example: "Hi, looking for a 2 bed in Parkhurst under R1.4m" ->
{"budget": "R1.4m", "suburb": "Parkhurst", "bedrooms": 2}
"""


def build_prompt(matches, budget, suburb, bedrooms):
    prompt = f"Buyer wants: {bedrooms}+ bedrooms in {suburb}, budget R{budget:,}.\n"
    prompt += "Matching listings:\n"
    for listing in matches:
        price = int(listing["price_zar"])
        prompt += f"- {listing['listing_id']}: {listing['bedrooms']}-bed {listing['property_type']} in {listing['suburb']}, R{price:,}. {listing['description']}\n"
    return prompt


def call_ai(rules, text):
    for attempt in range(2):
        try:
            return client.interactions.create(
                model=MODEL,
                system_instruction=rules,
                input=text,
                store=False,
            )
        except Exception as error:
            print("AI error:", error)
            if attempt == 0:
                time.sleep(2)
    return None


def describe_matches(matches, budget, suburb, bedrooms):
    prompt = build_prompt(matches, budget, suburb, bedrooms)
    reply = call_ai(SYSTEM_RULES, prompt)
    if reply is None:
        return None
    return reply.output_text


def extract_details(message):
    reply = call_ai(JSON_EXTRACT_RULES, message)
    if reply is None:
        return None
    return parse_details(reply.output_text)