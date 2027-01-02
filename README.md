# UZEX AI

[![Tests](https://github.com/zimiDev/uzex-ai/actions/workflows/tests.yml/badge.svg)](https://github.com/zimiDev/uzex-ai/actions/workflows/tests.yml)

**A team project built for the UZEX AI Hackathon 2026 (qualifying round).**

A FastAPI application for asking questions about a commodity exchange deal registry in Uzbek or Russian. The web interface presents the answer alongside its filters and supporting rows, with options to inspect the SQL and export the evidence as CSV.

<img src="docs/answer-flow.svg" width="100%" alt="Question goes to validated read-only SQL, then the answer and evidence are generated from returned rows.">

## Team

We built the prototype as a three-person team in November 2026.

| Member | Contribution in this repository |
| --- | --- |
| Bexzod Axmadjonov | Application code: data pipeline, question-to-SQL planning, validation, web interface and UZEX Talab |
| Azimjon Yusupov ([@zimiDev](https://github.com/zimiDev)) | Repository upkeep after the hackathon: documentation, offline API tests, CI and deployment checks |
| Abubakr | Team member |

The table follows the [commit history](https://github.com/zimiDev/uzex-ai/commits/main), so it does not show work done outside Git.

## Example question

> 2025 yilda paxta jami qancha tonna sotilgan?  
> How many tonnes of cotton were sold in 2025?

The app identifies the commodity, date range, and unit, then queries the registry for the matching quantity. See [more example questions](static/examples.json). The included dataset is a snapshot through October 30, 2026. It was made for the hackathon: every company, tax number and amount in it is fictional.

## How it works

1. A model proposes a SQL query using the question and available entity hints.
2. The app validates the SQL and runs it against a read-only DuckDB connection.
3. The model drafts a response template. Application code fills in the figures and names from the returned rows.
4. When a verifier is configured, the app can compare a second query's results with the first.

The repository also includes a market dashboard and **UZEX Talab**, a demand-focused exchange prototype.

## Demo without an API key

Set `UZEX_FAKE_LLM=1` when following the local setup below. Start with an [example question](static/examples.json), inspect the returned SQL and supporting rows, then export the result as CSV. For the system design, see the [architecture overview](docs/architecture.html).

## Run locally

Use Python 3.12 and the included `data/uzex.duckdb` snapshot. Create and activate a virtual environment, then run:

```bash
python -m pip install -r requirements.txt
```

Copy [`.env.example`](.env.example) to `.env` and set `GEMINI_API_KEY` for live answers. To try the app without a provider key, set `UZEX_FAKE_LLM=1` in `.env` instead. The fake planner is intended for an offline demo.

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open [the registry assistant](http://127.0.0.1:8000/tahlil) to ask the example question above. The [home page](http://127.0.0.1:8000/) opens UZEX Talab. Both share the [interactive API docs](http://127.0.0.1:8000/docs).

To check the registry assistant from a terminal, run these commands after Uvicorn starts:

```bash
curl -fsS http://127.0.0.1:8000/api/health
curl -fsS http://127.0.0.1:8000/api/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"2025 yilda paxta jami qancha tonna sotilgan?","language":"uz"}'
```

The health response includes `data_asof` and `fake_llm`. The answer response includes the generated SQL, supporting rows, and a `session_id` to reuse for follow-up questions. Fetch the UI's example groups with `GET /api/examples`.

## Verify

Run `python -m pytest -q` from the repository root. The fake planner and bundled snapshot support local checks without a Gemini API key. The live provider is not exercised by the offline suite. Four source-to-snapshot comparisons run only when the corresponding raw CSV files are available; the public checkout skips those comparisons explicitly. [CI runs](https://github.com/zimiDev/uzex-ai/actions).

## Repository layout

| Path | Contents |
| --- | --- |
| [`app/`](app/) | FastAPI endpoints, query planning, SQL validation, and answer rendering |
| [`pipeline/`](pipeline/) | Data normalization and DuckDB build scripts |
| [`static/`](static/) | Web interface and example questions |
| [`tests/`](tests/) | Pytest suite, runnable with `python -m pytest -q` |
| [`Dockerfile`](Dockerfile) and [`docker-compose.yml`](docker-compose.yml) | Container and Caddy deployment configuration |
