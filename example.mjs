// Run: npm install && APIFY_TOKEN=... node example.mjs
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
