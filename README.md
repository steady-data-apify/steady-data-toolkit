# Steady Data toolkit

Turn PDFs into Markdown, see what websites are built with, find public company contacts, check domains and run bulk API calls. Use it from the command line, from Python, or from an AI agent.

The work runs on five tools we publish on [Apify](https://apify.com/steady_data). You need a free Apify account. The tools charge per successful result, failed results are free, and this client stops at $0.10 a run unless you raise the limit.

## Quick start

```bash
git clone https://github.com/steady-data-apify/steady-data-toolkit
cd steady-data-toolkit/skills/steady-data
export APIFY_TOKEN=your_token
python3 steady.py pdf https://arxiv.org/pdf/1706.03762 > paper.md
python3 steady.py tech wordpress.org drupal.org
python3 steady.py domains my-new-idea-2027.com example.com
python3 steady.py contacts --file companies.txt --csv contacts.csv
python3 steady.py curl "curl 'https://api.apify.com/v2/store?limit=1'"
```

One file, Python 3.8 or later, nothing to install.

## Use it in Python

Copy `steady.py` next to your script.

```python
from steady import run
rows = run("pdf", ["https://arxiv.org/pdf/1706.03762"], token="your_token")
print(rows[0]["text"])
```

## Use it from an AI agent

Apify's MCP server can offer just these tools to your agent:

```json
{
  "mcpServers": {
    "steady-data": {
      "url": "https://mcp.apify.com/?tools=steady_data/pdf-text-extractor,steady_data/website-tech-detector,steady_data/website-contact-finder,steady_data/domain-availability-checker,steady_data/api-request-runner"
    }
  }
}
```

There is also an [agent skill](skills/steady-data/SKILL.md) that tells an agent which tool to pick.

## Tools and limits

| Command | Tool | Price per 1,000 | Know before you use it |
|---|---|---|---|
| `pdf` | [PDF text extractor](https://apify.com/steady_data/pdf-text-extractor) | $2.50 | No OCR, so scanned PDFs return an error |
| `tech` | [Website tech detector](https://apify.com/steady_data/website-tech-detector) | $1.50 | Reads pages without a browser, so tools loaded by a tag manager can be missed |
| `contacts` | [Website contact finder](https://apify.com/steady_data/website-contact-finder) | $1.00 | Only contacts the site itself publishes. Follow GDPR, CAN-SPAM and similar laws |
| `domains` | [Domain availability checker](https://apify.com/steady_data/domain-availability-checker) | $1.00 | Lookups for .io, .me and .shop fail at times |
| `curl` | [API request runner](https://apify.com/steady_data/api-request-runner) | $0.50 | Responses are cut at 2 MB |

Prices are as of December 2026. The tool pages have the current ones.

## Who makes this

Steady Data publishes these tools and earns from their use. The code here is under the MIT license.
