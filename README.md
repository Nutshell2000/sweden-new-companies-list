# Sweden New Companies List: Bolagsverket open data as rows

Every company registered in Sweden in the last N days, or any segment by SNI industry code, city, postcode, legal form or name, from the official Bolagsverket and SCB open data. Org.nr, VAT number, address and business description. No scraping.

This repo is a working example of calling the [Sweden New Companies List](https://apify.com/spellzcode/sweden-new-companies-leads) Apify actor from Node.js, Python, or without code. The actor runs on Apify's cloud; you pay per result and Apify's free plan includes $5 of monthly credit.

Made by SpellzCode, who also run the actor. Not affiliated with any site named here.

## What people use it for

- Sell to companies in their first weeks (accounting, banking, insurance, web, telecom)
- Build territory lists by industry and postcode
- Size a market: how many active companies of one kind in one place

## Quick start without code

1. Open **[the actor on Apify](https://apify.com/spellzcode/sweden-new-companies-leads)** and sign in (free).
2. Paste your inputs, press **Start**.
3. Download the results as CSV, Excel or JSON, or connect them to Google Sheets, Make, Zapier or n8n.

## Quick start with code

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations), then:

```bash
git clone https://github.com/Nutshell2000/sweden-new-companies-list.git
cd sweden-new-companies-list
npm install
APIFY_TOKEN=your_token node example.mjs
```

Node.js ([example.mjs](example.mjs)):

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  "registeredLastDays": 30,
  "legalForms": [
    "AB"
  ],
  "cities": [
    "Göteborg"
  ],
  "maxResults": 100
};

const run = await client.actor('spellzcode/sweden-new-companies-leads').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

for (const c of items) console.log(c.companyId, c.name, c.registered, c.address?.city ?? '');
```

Python ([example.py](example.py)):

```python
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
```

## Input

```json
{
  "registeredLastDays": 30,
  "legalForms": [
    "AB"
  ],
  "cities": [
    "Göteborg"
  ],
  "maxResults": 100
}
```

All fields are described on the actor's **Input** tab.

## Output (one row)

```json
{
  "companyId": "556703-7485",
  "vatNumber": "SE556703748501",
  "name": "Spotify AB",
  "legalFormCode": "AB",
  "registered": "2006-05-10",
  "industryCodes": [
    {
      "code": "60.100"
    }
  ],
  "businessDescription": "Bolaget har till föremål för sin verksamhet att ...",
  "address": {
    "street": "Regeringsgatan 19",
    "postcode": "11153",
    "city": "STOCKHOLM"
  },
  "dataAsOf": "2026-11-09"
}
```

## Price

$3 per 1,000 companies. Apify's paid plans get 10% to 30% off. Each run also has Apify's standard $0.00005 start charge.

## Limits

- The registers publish weekly; a new registration appears one to two weeks after it happened. Use 30 days or more.
- No phone numbers, emails, websites, owners or financials: the register does not contain them. Sole traders are not included.

## Guide

A longer walk-through: [every new swedish company from the last 30 days as a spreadsheet from bolagsverkets open data](https://dev.to/spellzcode/every-new-swedish-company-from-the-last-30-days-as-a-spreadsheet-from-bolagsverkets-open-data-49ee)

## More tools

[All SpellzCode Apify actors](https://github.com/Nutshell2000/spellzcode-apify-actors): LinkedIn, TikTok and Threads profiles, company registers, contact details, email cleaning, PDFs, jobs, reviews and SEO.

## License

The example code in this repo is MIT licensed.
