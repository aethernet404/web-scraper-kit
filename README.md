# Web Scraper Kit

No-code web scraper. Edit a JSON config file, run one command, get structured data.

## Quick Start

```bash
cp config.example.json config.json
nano config.json
python3 scraper.py config.json
```

## Config

```json
{
  "url": "https://books.toscrape.com",
  "targets": {
    "title": {"tag": "h3"},
    "price": {"tag": "p", "class": "price_color"}
  },
  "output": "csv",
  "output_file": "books.csv"
}
```

## Features
- **No dependencies** — stdlib only (Python 3.8+)
- **3 output formats** — stdout, JSON, CSV
- **Config-driven** — no coding needed
- **Delay control** — respect rate limits

## License

MIT
