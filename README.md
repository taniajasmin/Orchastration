# Prompt Version Control & Safe Rollout System

A lightweight system to safely propose, test, and deploy changes to AI prompts (especially for templated generation like medical SOAP notes).

Keeps track of prompt versions per template, allows site-specific change requests, runs automated similarity tests against the current active version, and only publishes changes that pass configurable thresholds.

## Features

- Versioned prompt history per template
- Site-specific change requests (multi-tenant friendly)
- Automatic similarity scoring between old and new prompt using GPT-4
- Threshold-based auto-approve / reject logic (currently >80 similarity = pass)
- Atomic publish operation (deactivates old version → activates new one)
- SQLite backend (easy to start, portable)

## Project Structure

```text
.
├── app.py          # FastAPI endpoints: run test + publish
├── ai.py           # Prompt similarity comparison logic (OpenAI)
├── db.py           # SQLAlchemy engine & session setup
├── models.py       # SQLAlchemy models (TemplateVersion, ChangeRequest, TestResult)
├── seed.py         # Example data — initial template + sample change request
└── templates.db    # SQLite database (created on first run)
```

## Current Database Schema

### Current Database Schema

| Table               | Purpose                               | Important Columns                                      |
|---------------------|---------------------------------------|----------------------------------------------------------------|
| `template_versions` | Historical & active prompt versions   | `template_id`, `version`, `prompt`, `is_active`                |
| `change_requests`   | Proposed changes (per site)           | `template_id`, `site_id`, `requester`, `new_prompt`, `status`  |
| `test_results`      | Similarity test outcomes              | `request_id`, `score`, `passed`                                |


## Prerequisites

- Python 3.9+
- OpenAI API key

## Installation
```Bash
# create virtual environment 
python -m venv .venv
source .venv/bin/activate    # Linux/macOS
# or
.venv\Scripts\activate       # Windows

# install dependencies
pip install fastapi uvicorn sqlalchemy openai
```


## Set OpenAI API key
``` Bash
export OPENAI_API_KEY="sk-..."
# or add to .env file and load it in ai.py if preferred
```


## Initialize database & seed example data
``` Bash
python seed.py
```
This creates templates.db and adds:

- Template SOAP v1 (active)
- One change request from "AlphaMed" site

## Run the API
```Bash
uvicorn app:app --reload
```
API will be available at: http://127.0.0.1:8000
Docs at: http://127.0.0.1:8000/docs


## API Endpoints (examples)

### API Endpoints (examples)

| Method | Endpoint                  | Description                                      | Response example                      |
|--------|---------------------------|--------------------------------------------------|---------------------------------------|
| POST   | `/run_test/{request_id}`  | Run similarity test vs current active prompt     | `{"score": 87.5, "passed": true}`     |
| POST   | `/publish/{request_id}`   | Publish approved change (becomes new active)     | `{"status": "live"}`                  |


## Example workflow:
``` Bash
# Test change request #1
curl -X POST http://localhost:8000/run_test/1

# If passed → publish
curl -X POST http://localhost:8000/publish/1
```

## Current Limitations / Roadmap Ideas

- No authentication / authorization yet
- Hardcoded 80% similarity threshold
- Only GPT-4 similarity (no output example comparison)
- No webhook / notification on pass/fail
- No versioning / git-like diff visualization of prompt changes
- Single-threaded SQLite (fine for prototype, not for high concurrency)
