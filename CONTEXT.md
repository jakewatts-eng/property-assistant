# Context for Claude

This file brings a new AI assistant up to speed on this project in one read. It is written for Claude, but it also works as a plain description of where the project stands.

## Goal

An enquiry assistant for an estate agent at RE/MAX Evolve in Johannesburg (Bryanston, Braamfontein, Parkhurst). A buyer writes what they want in their own words, the assistant works out their budget, suburb and bedrooms, finds matching listings, describes the best three in a short reply with real prices only, and offers to book a viewing. If there are no matches, or the buyer wants a viewing, it asks for consent and saves the lead.

This is Jake Watts' CS50x final project and a portfolio piece, not a business yet.

## Stack

- Python 3 on macOS (zsh). Always `python3`, never `python`.
- Standard library `csv` for listings, no database.
- Google Gemini (`google-genai` SDK) for the AI parts, with the API key in a gitignored `.env` loaded by `python-dotenv`.
- `pytest` for tests.
- VS Code, with Copilot and IntelliSense deliberately switched off so Jake writes the code himself.
- Public GitHub repository: https://github.com/jakewatts-eng/property-assistant

## File layout

```
main.py                     console flow: asks, matches, describes, books
assistant/__init__.py
assistant/listings.py       load_listings(path) reads the CSV
assistant/search.py         find_matches(..., needs_pets=False), by_price, top_matches(matches, count=3)
assistant/parsing.py        parse_budget, parse_bedrooms, is_yes
assistant/extract.py        parse_details(json_text) turns AI JSON into a dict (budget, suburb, bedrooms, pets)
assistant/ai.py             MODEL, call_ai (retries once), describe_matches, extract_details
assistant/guard.py          find_prices, prices_are_valid(reply, matches, budget)
assistant/lead.py           save_lead(path, ...) appends to data/leads.csv
tests/                      test_search.py, test_parsing.py, test_guard.py,
                            test_leads.py, test_extract.py
data/joburg_sample_listings.csv   15 fake listings, FAKE-JHB-001 to 015, 12 available
requirements.txt            pytest, google-genai, python-dotenv
docs/demo.png               demo screenshot shown in the README
```

`data/leads.csv` and `.env` are gitignored and must stay out of the repository. Listing columns are: `listing_id, status, property_type, suburb, price_zar, bedrooms, bathrooms, parking, size_m2, pet_friendly, levies_zar, description, listing_url`.

## Where the project is now

Steps 1 to 7 are done: loading and filtering listings, budget and bedroom parsing with South African formats (R, commas as decimals, k/m/mil/million), top three ranking, the Gemini description with South African system rules, the price guard that rejects any reply containing a price not in the matches, the console chat loop, POPIA consent, and lead saving. Step 7 added free-text enquiries: the AI returns JSON for budget, suburb and bedrooms, and the code only asks for whatever came back missing.

There are 50 passing tests. Run them with `python3 -m pytest` and the program with `python3 main.py`. The README shows a demo screenshot (`docs/demo.png`) of a full run: a free-text Bryanston enquiry, two matches, and a viewing booked.

Step 8a-8c (pets) done on 17 December: the AI's JSON now has a `pets` key (true/false), `parse_details` returns `pets` as True or False (never None), `find_matches` takes `needs_pets=False` and keeps only `pet_friendly == "yes"` listings when it is True, and `build_prompt`/`describe_matches` take `pets=False` so the reply mentions pet-friendliness. In `main.py` the fallback dict (when the AI fails) has `"pets": None`, and only then does it ask "Do you need a pet-friendly place?" using `is_yes`. Tested with the Bryanston dog message: only FAKE-JHB-010 returned.

**Next step is step 8d:** record which listing the buyer wants to view (ask which one when there are several, save its `listing_id` with the lead). Small tidy-ups waiting: "1 matches" should read "1 match", a space is missing before "The buyer has a pet" in `build_prompt`, and the lead could also save `pets`.

## Fixed: first AI call timing out (17 December)

`extract_details` returned `None` because the first Gemini request after start-up sometimes hangs until the 60 second client timeout. It was not the JSON or the model name. `ai.py` now has a `MODEL` constant (`gemini-3.6-flash`) used by both calls, and a `call_ai(rules, text)` helper that tries the request twice, two seconds apart, prints any error, and returns `None` only if both fail. `describe_matches` and `extract_details` both go through it. Expect to see one "AI error: Request timed out" line on some runs; the retry then succeeds.

## Environment notes

The project now lives at `/Users/jakewatts/Library/CloudStorage/OneDrive-Personal/Projects/Coding Projects/property-assistant`. It was moved there from `Documents/Projects`, which broke the old `.venv` because a virtual environment stores the absolute path it was built at. A moved venv cannot be repaired, so it has to be rebuilt:

```
deactivate
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If dotenv imports fail in VS Code, run "Python: Select Interpreter" and pick `.venv`. Keep `.venv/` in `.gitignore`: OneDrive syncing thousands of small environment files while Python runs can corrupt it.

## How to work with Jake on this

- Introduce one new idea per session. He felt lost when the pace ran ahead of him, so the project moves at the speed of his CS50x progress.
- He writes the code himself. Give him the task, hints and test cases in words, and let him write the tests too. Only hand over boilerplate when it is repetitive.
- Work test-first where it makes sense, and check in after each small piece.
- No emoji anywhere, in code, commit messages or written content.
- Never push to his GitHub repositories. Give him the changes and let him commit them, so only his name appears as a contributor.
- Do not check GitHub after every step. Review the code he pastes, tell him to push, and check the repository once at the end of the session.
- He has Java habits to watch for: `++`, and putting quotes around variable names.
- Gemini free tier limits are tight: 20 requests a day and 5 a minute. Keep AI calls out of the tests and out of routine runs, and expect the occasional slow reply or timeout.
