#!/usr/bin/env python3
"""Small command line client for five Apify tools. Needs Python 3.8+ and nothing else.

  export APIFY_TOKEN=...            free account: https://console.apify.com/settings/integrations
  python3 steady.py files URL [URL...]         download files, or all files of a web page
  python3 steady.py clean URL [URL...]         merge CSV, Excel or Google Sheets links, remove equal rows
  python3 steady.py contacts SITE [SITE...]    public emails and phone numbers
  python3 steady.py domains DOMAIN [DOMAIN...] availability, registrar and expiry date
  python3 steady.py curl "curl 'https://...'"  run a curl command in the cloud

Options: --max-usd 0.10 (spending limit, this is the default), --csv FILE, --file FILE (read items from a file, one per line)
"""
import argparse, csv, json, os, sys, urllib.error, urllib.parse, urllib.request

API = "https://api.apify.com/v2/"
TOOLS = {
    "files": ("bulk-file-downloader", "links"),
    "clean": ("dataset-cleaner", "tableUrls"),
    "contacts": ("website-contact-finder", "websites"),
    "domains": ("domain-availability-checker", "domains"),
    "curl": ("api-request-runner", "curlCommands"),
}


def call(method, path, token, body=None):
    req = urllib.request.Request(
        API + path, method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as res:
            return json.load(res)
    except urllib.error.HTTPError as err:
        try:
            message = json.load(err)["error"]["message"]
        except Exception:
            message = err.reason
        sys.exit(f"Apify answered {err.code}: {message}")


def run(tool, items, token, max_usd=0.10):
    """Run one tool, wait for it and return its rows."""
    actor, field = TOOLS[tool]
    value = "\n".join(items) if tool == "curl" else items
    query = urllib.parse.urlencode({"waitForFinish": 60, "maxTotalChargeUsd": max_usd})
    info = call("POST", f"acts/steady_data~{actor}/runs?{query}", token, {field: value})["data"]
    while info["status"] in ("READY", "RUNNING"):
        info = call("GET", f"actor-runs/{info['id']}?waitForFinish=60", token)["data"]
    if info["status"] != "SUCCEEDED":
        sys.exit(f"The run ended as {info['status']}: {info.get('statusMessage')}")
    return call("GET", f"datasets/{info['defaultDatasetId']}/items", token)


def write_csv(rows, path):
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.DictWriter(f, keys)
        out.writeheader()
        for row in rows:
            out.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v for k, v in row.items()})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tool", choices=TOOLS)
    p.add_argument("items", nargs="*")
    p.add_argument("--file")
    p.add_argument("--csv")
    p.add_argument("--max-usd", type=float, default=0.10)
    a = p.parse_args()
    items = list(a.items)
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            items += [line.strip() for line in f if line.strip()]
    if not items:
        p.error("give at least one item, or use --file")
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first. A free Apify account has one under Settings > API & Integrations.")
    rows = run(a.tool, items, token, a.max_usd)
    if a.csv:
        write_csv(rows, a.csv)
        print(f"{len(rows)} rows saved to {a.csv}")
    elif a.tool == "files":
        for row in rows:
            print(row.get("fileUrl") or f"{row.get('url')}: {row.get('error')}")
    else:
        print(json.dumps(rows, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
