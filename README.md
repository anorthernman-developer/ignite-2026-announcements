# Microsoft Ignite 2026 announcements tracker

A public, sourced record of the product and service news from Microsoft Ignite 2026 (17-20 November 2026, San Francisco and online). Built for consultants, partners and IT leaders who need to know what was announced, what stage it is at and where Microsoft said it.

Primary source: the [Ignite 2026 live news blog](https://news.microsoft.com/events/ignite/2026/live-news/), then the [Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news/) and the official Microsoft blogs they link to. Every row cites an official page. Nothing is added without one.

Last build: 1 January 2027, 09:45 GMT. Announcements captured: 314 (295 from Ignite itself, 19 adjacent licensing, partner, November Copilot, Fabric feature summary, December security roundup and Copilot connectors update items, marked as such).

## Start here

| If you want | Open |
| --- | --- |
| The full list in Excel, filterable | [data/announcements.xlsx](data/announcements.xlsx) |
| One text file to paste into an LLM | [LLM.TXT](LLM.TXT) |
| What changed on each run | [CHANGELOG.md](CHANGELOG.md) |
| Search terms for Parallel Monitor and deep research | [search-terms/parallel-search-terms.md](search-terms/parallel-search-terms.md) |

## Files

| File | What it holds |
| --- | --- |
| [README.md](README.md) | This page |
| [LLM.TXT](LLM.TXT) | Key announcements as plain text, grouped by product family, one line each: status, title, availability, summary, source URL, id |
| [CHANGELOG.md](CHANGELOG.md) | Dated entries for every update run |
| [data/announcements.xlsx](data/announcements.xlsx) | Central spreadsheet. Tabs: Announcements (one row each, filterable table), Taxonomy - products, Taxonomy - lookups, Summary, Change log, Sources |
| [data/announcements.csv](data/announcements.csv) | Same rows as CSV |
| [data/announcements.json](data/announcements.json) | Same rows as JSON |
| [taxonomy/taxonomy.md](taxonomy/taxonomy.md) | Product hierarchy (family > product > capability) and every classification list |
| [taxonomy/taxonomy.json](taxonomy/taxonomy.json) | Machine-readable taxonomy |
| [ontology/ontology.md](ontology/ontology.md) | Entities and relations explained |
| [ontology/ontology.ttl](ontology/ontology.ttl) | OWL ontology in Turtle |
| [ontology/ontology.jsonld](ontology/ontology.jsonld) | JSON-LD context mapping the JSON data to the ontology |
| [metadata/schema.md](metadata/schema.md) | Every metadata field, its type and rules |
| [metadata/schema.json](metadata/schema.json) | JSON Schema used to validate each row |
| [search-terms/parallel-search-terms.md](search-terms/parallel-search-terms.md) | Monitor queries, a deep research prompt and keyword lists by category |
| [research/parallel/2026-11-18/](research/parallel/2026-11-18/README.md) | Raw output of the 3 Parallel test runs and the deep research run, with the review notes |
| [research/parallel/2027-01-01/](research/parallel/2027-01-01/summary.md) | Latest run (run 22): deep research, monitor sweep and summary |
| [research/parallel/2026-12-31/](research/parallel/2026-12-31/summary.md) | Run 21: deep research, monitor sweep and summary |
| [research/parallel/2026-12-17/](research/parallel/2026-12-17/summary.md) | Run 13: deep research, monitor, status and follow-up sweeps, verification fetches and summary |
| [research/parallel/2026-12-16/](research/parallel/2026-12-16/summary.md) | Run 12: deep research, monitor, status and follow-up sweeps, verification fetches and summary |
| [research/parallel/2026-12-07/](research/parallel/2026-12-07/summary.md) | Run 8: deep research, monitor and status sweeps, verification fetches and summary |
| [research/parallel/2026-12-02/](research/parallel/2026-12-02/summary.md) | Run 7: deep research, monitor sweep, verification fetches and summary |
| [research/parallel/2026-12-01/](research/parallel/2026-12-01/summary.md) | Run 6: deep research, monitor sweep, verification fetches and summary |
| [research/parallel/2026-11-30/](research/parallel/2026-11-30/summary.md) | Run 5: deep research, monitor sweep, verification fetches and summary |
| [scripts/data.py](scripts/data.py) | The source list of announcements |
| [scripts/build.py](scripts/build.py) | Rebuilds the spreadsheet, CSV, JSON and LLM.TXT from data.py |
| [scripts/taxonomy_gen.py](scripts/taxonomy_gen.py) | Rebuilds the taxonomy files |

## How it is structured

Each announcement is one row with 24 metadata fields (see [metadata/schema.md](metadata/schema.md)). The taxonomy has three product levels (family, product, capability area) and separate lists for announcement type, release status, audience, industry, Ignite scope and verification. The ontology links announcements to products, statuses, audiences, licences, partners and sources.

Status is kept twice: Microsoft's own wording in `status`, and a normalised `status_category` for filtering. Where one announcement has parts at different stages, the category is Mixed and the wording explains each part.

### Announcements by product family

| Product family | Count |
| --- | --- |
| Azure infrastructure and operations | 85 |
| Microsoft Copilot | 46 |
| Security, identity and compliance | 41 |
| Data and databases | 34 |
| AI models and Microsoft Foundry | 28 |
| Agents and agent governance | 20 |
| Windows, Windows 365 and endpoint management | 16 |
| Developer tools and GitHub | 10 |
| Licensing, pricing and partner programme | 9 |
| Business applications | 8 |
| Microsoft IQ | 6 |
| Microsoft Edge | 3 |
| Partnerships and ecosystem | 2 |

### Announcements by status

| Status category | Count |
| --- | --- |
| Mixed | 109 |
| GA | 68 |
| Public preview | 47 |
| Preview (stage not stated) | 29 |
| Announced | 22 |
| Frontier | 10 |
| Private or limited preview | 10 |
| Coming soon | 5 |
| Licensing change | 4 |
| Retirement | 3 |
| Milestone | 1 |

## Update cadence

During Ignite week (17-20 November 2026) the tracker is rebuilt 3 times a day. Each run re-reads the live news blog and the Book of News, adds new rows, updates any status changes, logs them in CHANGELOG.md and regenerates the spreadsheet and LLM.TXT. After the event the cadence drops to once a day to catch December GA dates.

## Rebuild locally

```
pip install openpyxl
python scripts/taxonomy_gen.py
python scripts/build.py
```

## Caveats

- Microsoft's Book of News notes its instant summaries are AI-generated. Rows are written from the full item text and product blogs.
- Rows marked with a verification value other than Book of News or an official blog are re-read on the next run.
- Known gaps: Security Copilot (no Ignite-dated official post found yet), Power Automate and Power Pages (only covered through the Power Platform and Copilot Ignite posts), the Teams Ignite what's-new post for end users (some Teams calling and meeting features are now covered from the November Copilot roundup), Exchange Online and most industry news. See [research/parallel/2026-12-17/summary.md](research/parallel/2026-12-17/summary.md) for the latest run.

Maintained for Craig Stanley. Not affiliated with Microsoft.
