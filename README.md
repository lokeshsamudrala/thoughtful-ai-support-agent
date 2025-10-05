# Thoughtful AI Support Agent

A simple chatbot I built for the Thoughtful AI coding challenge. It answers questions about their healthcare automation agents.

## What it does

Answers questions about:
- EVA (Eligibility Verification Agent)
- CAM (Claims Processing Agent)
- PHIL (Payment Posting Agent)

## Running it

```bash
pip install streamlit
streamlit run thoughtful_ai_agent.py
```

## Testing

```bash
python test_agent.py
```

## How it works

Uses basic string matching to find the best answer from a predefined set of questions. I added some keyword boosting for the agent names (EVA, CAM, PHIL) to improve accuracy.

The threshold is set to 0.5 to avoid false matches.

## Tech

- Python
- Streamlit for the UI
- difflib for string matching

Built this in about 25 minutes for the coding challenge.
