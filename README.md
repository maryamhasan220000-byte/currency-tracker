# currency-tracker

This was my first ever project with APIs.

I didn’t know what an API was beyond the definition. I didn’t know what a request was, what a response looked like, or why everyone kept talking about JSON. So I built something small enough to understand completely, and real enough to actually matter — a script that fetches live exchange rates and saves them to a CSV.

By the end, I understood APIs. Not just in theory.

-----

## What it does

Connects to ExchangeRate-API, pulls the latest conversion rates against USD, and saves one clean row to a CSV with today’s date and the rate for each tracked currency.

Currencies tracked: **EUR, GBP, INR, AED, JPY, CHF, CAD**

Run it every day and you get a historical record of how exchange rates move over time.

-----

## How it’s structured

```
currency_tracker/
├── main.py           # Runs the pipeline: fetch → transform → save
├── fetcher.py        # Calls the API, handles all errors
├── transformer.py    # Pulls the relevant rates and builds a clean row
├── storage.py        # Appends the row to CSV
├── setup_currency.py # First-time setup
├── config.json       # API key, base currency, tracked currencies — not committed
├── data/
│   └── exchange_rates.csv
└── logs/
```

-----

## The pipeline

**fetcher.py** builds the URL from config, makes the GET request, and handles everything that can go wrong:

- Non-200 status code → prints the code and returns None
- API returns `result != "success"` → catches the error message
- No internet connection → `ConnectionError`
- Slow API → `Timeout` at 10 seconds
- Anything else → catches and prints the exception

**transformer.py** takes the raw response, extracts today’s date and the rates for each tracked currency, and returns a single flat dictionary — one row, ready to store.

**storage.py** appends that row to the CSV. If the file doesn’t exist yet, it creates it with the right headers.

**main.py** calls all three in sequence. Three lines of actual logic.

-----

## What the output looks like

```
date,EUR,GBP,INR,AED,JPY,CHF,CAD
2025-05-28,0.92,0.79,83.4,3.67,149.2,0.89,1.36
2026-06-11,0.8659,0.7474,95.4052,3.6725,160.2795,0.798,1.3944
```

Each row is one day’s snapshot. Over time, it becomes a dataset.

-----

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/maryamhasan220000-byte/currency-tracker.git
cd currency_tracker
```

**2. Install dependencies**

```bash
pip install requests
```

**3. Create `config.json`**

```json
{
  "api": {
    "base_url": "https://v6.exchangerate-api.com/v6",
    "api_key": "YOUR_KEY_HERE",
    "base_currency": "USD"
  },
  "currencies_to_track": ["EUR", "GBP", "INR", "AED", "JPY", "CHF", "CAD"],
  "output": {
    "filepath": "data/exchange_rates.csv"
  }
}
```

Get a free API key at [exchangerate-api.com](https://www.exchangerate-api.com). The free tier gives 1,500 requests/month — more than enough.

**4. Run it**

```bash
python main.py
```

-----

## What I was actually learning here

This was my introduction to how the internet works at a code level:

- What an API endpoint actually is
- How to construct a URL with dynamic parts
- What HTTP status codes mean when you’re the one receiving them
- How JSON comes back from a real server and how to navigate it
- Why you check `result == "success"` and not just the status code
- How to separate a script into logical pieces instead of writing everything in one file

Every concept that felt abstract before — requests, responses, JSON parsing, error handling — became concrete once I had real data coming back and real errors to deal with.

-----

## Tech

Python · requests · ExchangeRate-API · CSV · config.json

-----

*First project. The one where APIs stopped being confusing.*
