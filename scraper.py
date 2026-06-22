#!/usr/bin/env python3
"""
Universal Web Scraper Kit — plug in your URL and selectors, get structured data out.
Saves to JSON, CSV, or prints to stdout.
"""
import csv
import json
import sys
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from html.parser import HTMLParser

class ScraperParser(HTMLParser):
    def __init__(self, targets):
        super().__init__()
        self.targets = targets
        self.results = []
        self.current = {}
        self.capture = False
        self.capture_name = None
    
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        for name, selector in self.targets.items():
            if tag == selector.get("tag", tag):
                cls = attrs_dict.get("class", "")
                target_cls = selector.get("class", "")
                if target_cls in cls:
                    self.capture = True
                    self.capture_name = name
                    self.current[name] = ""
    
    def handle_data(self, data):
        if self.capture and self.capture_name:
            self.current[self.capture_name] += data.strip()
    
    def handle_endtag(self, tag):
        if self.capture:
            self.results.append(dict(self.current))
            self.current = {}
            self.capture = False
            self.capture_name = None

def fetch_page(url, headers=None):
    req = Request(url, headers=headers or {"User-Agent": "Mozilla/5.0"})
    try:
        resp = urlopen(req)
        return resp.read().decode("utf-8", errors="ignore")
    except HTTPError as e:
        print(f"HTTP {e.code}: {url}", file=sys.stderr)
        return None

def scrape(config_file="config.json"):
    with open(config_file) as f:
        config = json.load(f)
    url = config["url"]
    targets = config["targets"]
    output = config.get("output", "stdout")
    delay = config.get("delay", 1)
    html = fetch_page(url, config.get("headers"))
    if not html:
        return
    parser = ScraperParser(targets)
    parser.feed(html)
    if output == "json":
        outpath = config.get("output_file", "output.json")
        with open(outpath, "w") as f:
            json.dump(parser.results, f, indent=2)
        print(f"Saved {len(parser.results)} items to {outpath}")
    elif output == "csv":
        outpath = config.get("output_file", "output.csv")
        if parser.results:
            with open(outpath, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=parser.results[0].keys())
                writer.writeheader()
                writer.writerows(parser.results)
        print(f"Saved {len(parser.results)} items to {outpath}")
    else:
        print(json.dumps(parser.results, indent=2))
    time.sleep(delay)

if __name__ == "__main__":
    import sys
    scrape(*sys.argv[1:])