# Property Assistant

An AI assistant for real estate agents that replies to buyers' enquiries immediately, so agents don't lose buyers due to slow responses.

**Built with:** Python, Google Gemini API, pytest, and an AI coding assistant  
**Status:** working console prototype, 46 tests passing. WhatsApp version next.

![A buyer's message and the assistant's reply](docs/demo.png)

## Why I built it

Real estate agents are frequently busy and can't always reply to an enquiry straight away. A buyer who waits often moves on to another agent. This assistant answers in seconds, any time of day, and hands serious buyers to the agent with their consent.

## How this was built

I built this project with substantial help from an AI coding assistant. I decided what the assistant should do, chose how it should behave, specified the rule that every price in a reply must be checked against the real listing data, and I tested and debugged it until it worked. A large part of the code itself was written with AI assistance rather than from my own knowledge, and I am still learning Python properly through CS50x. I am saying so plainly because I would rather be trusted than look impressive.

## What it does

- Reads the agent's listings from a CSV file
- Understands a buyer's message written in their own words, using Gemini to pull out the budget, suburb and bedrooms, and only asks for what is missing
- Understands messy budgets like "R1,2mil" or "950k"
- Finds available listings by budget, suburb and bedrooms, cheapest 3 first
- Uses Google Gemini to describe the matches in plain English
- Checks every price in the AI's reply against the real listings, and falls back to a safe message if one doesn't match
- Asks for POPIA consent before taking a buyer's name and number, then saves the lead

## How to run it

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file with your own key: `GEMINI_API_KEY=your-key-here`

```
python3 main.py
```

## Tests

```
python3 -m pytest
```

## What I learned

- AI can't be trusted with facts like prices so I wrote a regex check that compares
  every price in the AI's reply and shows a safe message if any price doesn't match.
- Real users type messy input. I found that "R1,2mil" was being read as 12 million
  instead of 1.2 million, because South Africans frequently use a decimal comma. I wrote a test for it first, then fixed it.
- Writing tests before fixing a bug. The project has 46 pytest tests, using made-up
  data and temporary files so they never touch real listings or buyer details.
- Privacy is part of the design. The assistant asks for POPIA consent before taking a buyer's name and number, it treats unclear answers as "no", and keeps leads and the API key out of the public repo
- Reading a traceback from the bottom up to find the real cause, like a number
  from input() still being text.
- Network calls fail. The first request to the AI sometimes timed out, so the assistant now retries once before giving up, and prints the error instead of hiding it.

## What's next

- Connect it to WhatsApp so buyers can message it directly
- Book viewings into the agent's calendar
