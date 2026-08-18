# Expense Tracker

A simple command-line expense tracker built in Python. Set a monthly budget for each category, log your spending as you go, and get warned the moment you're about to blow past your limit — no spreadsheets, no manual math.

This was my first solo project after finishing my Python course, built to actually apply what I learned instead of just watching more tutorials.

## Why I built this

I wanted something that actually solves a real problem I have — tracking where my money goes every month — while forcing myself to think through a project the way a real developer would: designing the data structure first, building one feature at a time, and debugging real errors instead of copy-pasting solutions.

## Features

- **Custom categories** — create as many spending categories as you want (Food, Bills, Travel, whatever fits your life), each with its own monthly budget limit
- **Real-time budget alerts** — the moment you log an expense that pushes you over budget, you get warned immediately, not at the end of the month
- **Budget check on demand** — see how much of any category's budget you've used so far
- **Monthly summary** — a full breakdown of spending per category, plus a grand total across everything
- **Edit expenses** — fix a wrong amount or typo without deleting and re-adding
- **Menu-driven, number-based input** — no need to type category names by hand; everything is picked from a numbered list
- **Data persists automatically** — everything is saved to a local `data.json` file, which is created for you automatically on first run

## How it works

All data is stored locally in a `data.json` file structured like this:

```json
{
  "food": {
    "limit": 15000,
    "Expense": [
      {"Expense": "lunch", "Price": 300}
    ]
  }
}
```

Each category holds its own budget limit and a running list of expenses. Every time you add, edit, or check something, the app reads this file, updates it in memory, and saves it straight back — so your data is always there the next time you open the app.

## Getting started

**Requirements:** Python 3 (no external libraries needed — just the standard `json` module).

```bash
git clone https://github.com/HannanMansoor2008/expense-tracker-python.git
cd expense-tracker-python
python main.py
```

That's it — no setup, no config. The first time you add a category, `data.json` is created automatically in the same folder.

## Example usage

```
The following is the menu:
1: Add category
2: Add expense
3: Check budget
4: Monthly summary
5: Edit the expense
Choose the number (or '0' to finish): 1

Enter the category name (or 0 to finish): food
Enter the monthly limit for food: 15000
Enter the category name (or 0 to finish): 0
```

## What I learned building this

- Structuring nested data (categories → limits + expense lists) as a dictionary of dictionaries, and reasoning through the shape *before* writing any code
- Reading and writing JSON files so data survives between runs
- Handling real bugs: `KeyError`s from typos, `UnboundLocalError` from a variable never getting assigned inside a failed `try`, string immutability catching me off guard with `.lower()`
- Input validation with `try/except` so bad input doesn't crash the whole program
- Refactoring repeated code into small reusable functions once I saw the same pattern show up three times

## Possible future improvements

- Multi-user support (currently single-user, by design, for v1)
- Export monthly summaries to CSV or PDF
- A simple spending chart using matplotlib
- Percentage-based budget warnings ("you've used 80% of your Food budget")

## About

Built by [Hannan Mansoor](https://github.com/HannanMansoor2008) — a college student learning AI, data science, and software development from scratch, one shipped project at a time.
