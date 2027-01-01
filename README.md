# marketlens-ai

An Indian stock market lakehouse built with PySpark and Delta Lake on Databricks Free Edition. A RAG-based research assistant is planned.(In progress)

## Architecture

```mermaid
flowchart LR
    A[NSE bhavcopy CSVs] --> B[Landing volume]
    B -->|Auto Loader| C[Bronze]
    C -->|Streaming + MERGE| D[Silver]
    C --> Q[Rejected rows]
    D --> E[Gold]
    R[Nifty 50 list] -->|Broadcast join| E
```

## Pipeline

- **Bronze:** incremental file ingestion with source file and load time.
- **Silver:** EQ and BE series only, typed, validated, de-duplicated and merged. Invalid rows are quarantined.
- **Gold:** daily return, 20-day moving average and volatility, volume spikes, Nifty 50 flag.
- **Orchestration:** a Lakeflow job runs Bronze, Silver and Gold in order.

## Data

490 trading days from January 2025, about 1.6 million Bronze rows and 1.24 million Silver rows.

## How to run

1. Run `notebooks/01_setup`, and create the `reference` volume.
2. Run `python3 scripts/download_bhavcopy.py`, then upload the CSVs to the `landing` volume.
3. Upload `ind_nifty50list.csv` to the `reference` volume.
4. Run notebooks 02, 03 and 04, or the `marketlens_daily` job.

Check NSE's terms of use before downloading or publishing data.

## Limitations

- Prices are not adjusted for splits or other corporate actions.
- The Nifty 50 flag reflects current constituents, not historical membership.
- iles are downloaded and uploaded manually; the job starts automatically on file arrival.

## Roadmap

Company filings and RAG, an AI agent with evaluation, and a public web app.