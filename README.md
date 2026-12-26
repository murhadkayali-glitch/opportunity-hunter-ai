# Opportunity Hunter AI
Kayali AI Studio · Hackmas

[Watch the 28-second demo](https://murhadkayali-glitch.github.io/opportunity-hunter-ai/) · [Video file](docs/demo.mp4)

Built with AI assistance for design, implementation and testing.

Which opportunity is worth your next hour? Try the six fictional examples, inspect the $900 offer that asks for a deposit, then lower the fee ceiling to 9%. Run a live scan and check an issue against its original source.

## Run locally
Use Python 3.11 or newer. No Python dependencies are needed for the app.

- Windows users can run Start-Windows.cmd and open http://127.0.0.1:8709
- On macOS or Linux run `HUNTER_PUBLIC=1 python3 agent.py` and open http://127.0.0.1:8080
- Opening index.html alone gives an offline demo. Live search requires the server.

## How it works
The Sprite locates the GitHub connector with sprite-env and reads up to 40 recently updated public, open, unassigned issues labeled bounty. The scan is cached for five minutes. Local public mode uses GitHub's anonymous API and may hit rate limits. The hosted mode requires the connector and fails closed if unavailable.

The browser combines explicit constraints with a small Naive Bayes preference model. A lead needs human review. Check funding, eligibility, assignment and payout terms before starting. No automated applications or payments.

## Reproduce the hosted setup
Use a dedicated organization and authorize the GitHub connector for opportunity-hunter-ai. Review connector permissions. Verify billing and available credits first. Hosting consumes credit and may incur charges. The flag records your confirmation only. With an authenticated Fly CLI and FLY_ORG set to the organization slug, run `python3 deploy.py --free-credit-confirmed`. The script creates an admin-only Sprite with a 45-second idle timeout and sets a monthly usage limit of USD 0.35 on creation. It uploads only agent.py and index.html. Revoke connector permissions when finished.

## Tests
Run `python3 test_gateway.py` and `node smoke.cjs`. Optional browser tests require `python3 -m pip install playwright` and `python3 -m playwright install chromium`. Run `python3 check.py` for UI checks and `python3 test_live.py` for an online public API test.
