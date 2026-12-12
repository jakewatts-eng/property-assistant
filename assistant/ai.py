from dotenv import load_dotenv
from google import genai

def build_prompt(matches, budget, suburb, bedrooms):
    prompt = f"Buyer wants: {bedrooms}+ bedrooms in {suburb}, budget R{budget:,}.\n"
    prompt += "Matching listings:\n"
    for listing in matches:
        price = int(listing["price_zar"])
        prompt += f"- {listing['listing_id']}: {listing['bedrooms']}-bed {listing['property_type']} in {listing['suburb']}, R{price:,}. {listing['description']}\n"

    return prompt

load_dotenv()
client = genai.Client()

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

def describe_matches(matches, budget, suburb, bedrooms):
    prompt = build_prompt(matches, budget, suburb, bedrooms)
    reply = client.interactions.create(
        model="gemini-3.5-flash",
        system_instruction=SYSTEM_RULES,
        input=prompt,
        store=False,
    )
    return reply.output_text