# Steady Data toolkit

Run bulk API calls, download files and images from a list of links, clean and merge lists, find public company contacts and check domains. Use it from the command line, from Python, or from an AI agent.

The work runs on five tools we publish on [Apify](https://apify.com/steady_data). You need a free Apify account. Failed results are free, the table below says what is charged, and this client stops at $0.10 a run unless you raise the limit.

## Quick start

```bash
git clone https://github.com/steady-data-apify/steady-data-toolkit
cd steady-data-toolkit/skills/steady-data
export APIFY_TOKEN=your_token
python3 steady.py files https://www.irs.gov/pub/irs-pdf/fw9.pdf https://www.python.org/
python3 steady.py clean https://raw.githubusercontent.com/steady-data-apify/steady-data-toolkit/main/examples/products.csv --csv clean.csv
python3 steady.py domains my-new-idea-2027.com example.com
python3 steady.py contacts --file companies.txt --csv contacts.csv
python3 steady.py curl "curl 'https://api.apify.com/v2/store?limit=1'"
```

One file, Python 3.8 or later, nothing to install.

## Use it in Python

Copy `steady.py` next to your script.

```python
from steady import run
rows = run("files", ["https://www.irs.gov/pub/irs-pdf/fw9.pdf"], token="your_token")
print(rows[0]["fileUrl"])
```

## Use it from an AI agent

Apify's MCP server can offer just these tools to your agent:

```json
{
  "mcpServers": {
    "steady-data": {
      "url": "https://mcp.apify.com/?tools=steady_data/bulk-file-downloader,steady_data/dataset-cleaner,steady_data/website-contact-finder,steady_data/domain-availability-checker,steady_data/api-request-runner"
    }
  }
}
```

There is also an [agent skill](skills/steady-data/SKILL.md) that tells an agent which tool to pick.

## Ready-made jobs

Each link opens a public example with its input and results. Run it as it is, or put in your own list.

- [Find emails for Google Maps leads](https://apify.com/steady_data/website-contact-finder/examples/find-emails-for-google-maps-leads)
- [Make an API call for every row of a CSV file or Google Sheet](https://apify.com/steady_data/api-request-runner/examples/google-sheet-or-csv-to-api-calls)
- [Convert a JSON API response to CSV](https://apify.com/steady_data/api-request-runner/examples/json-api-to-csv)
- [Find which of your domains expire soon](https://apify.com/steady_data/domain-availability-checker/examples/domains-expiring-soon)
- [Download images from a list of URLs as one ZIP](https://apify.com/steady_data/bulk-file-downloader/examples/download-images-from-list-of-urls)
- [Download product images and name them by SKU](https://apify.com/steady_data/bulk-file-downloader/examples/download-product-images-by-sku)

For n8n there is a [workflow that fills in missing emails and phone numbers](n8n/fill-missing-company-contacts.json) for a list of companies once a week. Import the file, then follow the green note. Tested with n8n 2.50.

## Tools and limits

| Command | Tool | Price per 1,000 | Know before you use it |
|---|---|---|---|
| `files` | [Bulk image and file downloader](https://apify.com/steady_data/bulk-file-downloader) | $2.00 | Per file of up to 10 MB. Pages are read without a browser, so files that scripts load later can be missed |
| `clean` | [Dataset cleaner](https://apify.com/steady_data/dataset-cleaner) | $0.20 | Per row read, duplicates included. From the command line it takes links to CSV, Excel or Google Sheets files |
| `contacts` | [Website contact finder](https://apify.com/steady_data/website-contact-finder) | $1.00 | Only contacts the site itself publishes. Follow GDPR, CAN-SPAM and similar laws |
| `domains` | [Domain availability checker](https://apify.com/steady_data/domain-availability-checker) | $1.00 | Lookups for free .shop and .es names fail at times |
| `curl` | [API request runner](https://apify.com/steady_data/api-request-runner) | $0.50 | Responses are cut at 10 MB |

Prices are as of December 2026. The tool pages have the current ones.

## Who makes this

Steady Data publishes these tools and earns from their use. The code here is under the MIT license.
