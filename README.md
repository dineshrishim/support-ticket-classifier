# Customer Support Ticket Classifier
A Streamlit website that classifies issues from users into categories and gives solutions using a Python rule-based system.

## What it does
- Takes user input describing an issue
- Classifies it into:
  - Billing
  - Account
  - Technical
  - Shipping
- Gives a suggested solution with a confidence score

## How it works
The system uses keyword-based scoring:
- Each category has associated keywords
- Input text is scanned for matches
- Category with highest match count is selected

## Example
Input:
my app keeps crashing

Output:
Technical
Restart the app or clear cache.

## How to run
```bash
streamlit run app.py
