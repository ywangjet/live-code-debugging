# ticket-tools

## What this code is about

A company receives customer support tickets ("my parcel is late", "I was
charged twice", ...). Before an LLM reads them and drafts a reply, a few small
helpers prepare the data. This repo contains those helpers:

| Module | What it does | Example |
|---|---|---|
| `batching.chunk` | Groups tickets into batches so the LLM gets several per request | 5 tickets, batch size 2 -> `[[1, 2], [3, 4], [5]]` |
| `metrics.hours_to_resolve` | Computes how many hours each ticket took to resolve | opened Mar 1 09:00, resolved Mar 2 15:00 -> 30 hours |
| `enrich.attach_customer_tier` | Adds the customer's tier (gold, basic, ...) to each ticket | ticket from customer 1 -> tier `gold` |
| `privacy.redact_emails` | Removes email addresses from ticket text before it is sent to the LLM | `write to a@b.com` -> `write to [EMAIL]` |

You do not need any LLM knowledge. There is no LLM call in this repo, only
plain Python and pandas. Each function has a docstring that says what it should
do, and the tests in `tests/` check that.

## Setup (please do this before the interview)

Requirements: Python 3.10+. Use whatever tooling you normally use.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

You should see some failing tests. That is expected.

## During the interview

- Share your screen and use your own editor and terminal.
- Coding agents and AI autocomplete are off. Documentation and web search are fine.
- Please think out loud. How you work matters more than how fast you are.

Your tasks are explained during the call.
