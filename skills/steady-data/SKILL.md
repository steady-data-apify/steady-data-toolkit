---
name: steady-data
description: Convert PDF links to Markdown, detect a website's tech stack, find a company's public contacts, check domain availability or expiry, or run bulk API calls, through Apify. Use when a task needs one of these for a list of items.
---
# Steady Data tools

Run `python3 steady.py <tool> <items>` from this folder with APIFY_TOKEN set, or call the Actor through Apify's API or MCP server. These tools cost money per successful result, so tell the user the expected cost before a run of more than 100 items.

| Need | Tool | Main input |
|---|---|---|
| Text of a PDF that has a link | `pdf` | PDF links |
| CMS, shop platform, analytics or email provider of a site | `tech` | domains |
| Public email or phone number of a company | `contacts` | domains |
| Whether a domain is free, or when it expires | `domains` | domains |
| The same API call for many values | `curl` | curl commands |

- Check `success` on every row. Failed rows carry `error` and are free.
- `pdf` has no OCR. If `likelyScanned` is true, use an OCR tool instead.
- `available: true` means the registry has no record. Tell the user to confirm with a registrar.
- If one page or one call is enough and you can fetch it yourself, do that instead.

Made by Steady Data, which earns from these tools. An Apify account is needed. Ask the user before spending money. Do not use contact results for unsolicited bulk email.
