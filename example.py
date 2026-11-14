# Run: pip install apify-client && APIFY_TOKEN=... python example.py
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "registeredLastDays": 30,
    "legalForms": [
        "AB"
    ],
    "cities": [
        "Göteborg"
    ],
    "maxResults": 100
}

run = client.actor("spellzcode/sweden-new-companies-leads").call(run_input=run_input)
for c in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(c.get('companyId'), c.get('name'), c.get('registered'), (c.get('address') or {}).get('city'))
