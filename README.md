# Cleveland Flight Deals Newsletter Starter Kit

This repo helps you automatically fetch cheap flight deals from Cleveland (CLE/CAK) and generate a ready-to-paste Markdown newsletter for beehiiv.

## Setup

1. Create a GitHub repo and upload these files.
2. Add your Kiwi Tequila API key as a GitHub secret (`KIWI_API_KEY`).
   - If Kiwi doesn’t work (403 error), use Travelpayouts instead and adapt the script.
3. Enable GitHub Actions and trigger the workflow manually the first time.

## Outputs
- `deals.md`: newsletter content (paste into beehiiv).
- `history.csv`: rolling history to calculate baselines.
