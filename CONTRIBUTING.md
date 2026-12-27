# Contributing

Thanks for your interest in the CORS Misconfig Audit.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for verdict or probe changes.
- Test only endpoints you own or are authorised to test. Local test servers preferred.
- Add tests for lowercase headers, null origin, lookalikes, preflight, and duplicates.
