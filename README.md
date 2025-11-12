# Forager Lite

A scalable prototype of an always-on B2B prospect discovery engine.

## Architecture
![System Design](SystemDesign.png)

### Description
Forager Lite simulates how Forager AI automates web prospecting:
- Crawl company pages
- Parse and index data
- Search or re-crawl as needed
- Integrate with CRM or scheduler

### API Endpoints
See `/crawl`, `/search`, `/recrawl` in the running app.

To run locally:
```bash
uvicorn app.main:app --reload
