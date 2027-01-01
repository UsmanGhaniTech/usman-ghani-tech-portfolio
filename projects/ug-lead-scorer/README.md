# UG Lead Scorer

A lightweight, dependency-free Python tool to prioritize publicly sourced business prospects for digital marketing and automation services.

## Why this exists

Freelancers often collect prospect lists but need a consistent way to decide who to research first. UG Lead Scorer applies a transparent checklist and adds a score and priority label to each CSV row.

## Requirements

- Python 3.9+
- No third-party packages
- Works offline on Windows, macOS and Linux

## Input CSV

Required columns:

| Column | Accepted values | Points |
| --- | --- | ---: |
| `business_fit` | yes/no | 3 |
| `website` | non-empty URL or domain | 1 |
| `public_contact` | yes/no | 1 |
| `recent_activity` | yes/no | 2 |
| `ads_or_growth_signal` | yes/no | 2 |
| `service_need` | yes/no | 3 |

The score is a prioritization aid, not proof that a business needs a service. Verify every prospect and use only public, appropriate contact information.

## Run

```bash
python lead_scorer.py prospects.csv
```

Optional output path:

```bash
python lead_scorer.py prospects.csv --output scored-prospects.csv
```

The output preserves the input columns and adds `lead_score` and `priority`.

## Priority bands

- High: 9–12
- Medium: 5–8
- Low: 0–4

## Example CSV

See `sample_prospects.csv`.

## Responsible use

- Do not guess email addresses or collect private/personal data.
- Respect website terms, platform rules and opt-out requests.
- Manually verify signals before contacting a business.
- This tool does not send messages, scrape websites or access accounts.

## Author

**Usman Ghani** — Usman Ghani Tech  
Digital Marketing | E-commerce Support | AI Automation

Portfolio: https://usman-ghani-tech.pages.dev
