# Marketing Analytics Pipeline

## Overview
An end-to-end ELT pipeline that extracts marketing data from ad platforms (Google Ads, Facebook Ads, GA4), loads it into BigQuery, and transforms it using dbt into analytics-ready tables for campaign performance reporting.

## Architecture
![Pipeline Architecture](docs/architecture.png)

## Tools Used
- **Python** — API data extraction and loading to BigQuery
- **Google BigQuery** — Cloud data warehouse
- **dbt** — Data transformation and testing
- **Looker Studio** — Dashboard and reporting

## Pipeline Structure

| Layer | Models | Description |
|-------|--------|-------------|
| **Extract** | `load_mock_data.py` | Python script pulls from 3 ad platforms and loads raw data to BigQuery |
| **Staging** | `stg_ad_spend`, `stg_campaigns`, `stg_conversions` | Clean and rename raw fields |
| **Intermediate** | `int_campaign_performance` | Joins spend, campaigns, and conversions with calculated metrics (CTR, CPC, CPA) |
| **Marts** | `fct_daily_ad_metrics`, `fct_campaign_roas`, `fct_channel_summary` | Business-ready tables for daily reporting, ROAS analysis, and channel comparison |

## Data Quality
- 9 dbt tests across all staging models
- Tests include: `unique`, `not_null`, `accepted_values`
- All tests passing ✅

## dbt Lineage Graph
![Lineage Graph](docs/lineage.png)

## How to Run

### 1. Extract — Load raw data to BigQuery
```bash
python extract/scripts/load_mock_data.py
```

### 2. Transform — Run dbt models
```bash
cd marketing_pipeline
dbt run
```

### 3. Test — Validate data quality
```bash
dbt test
```

### 4. Documentation — Generate and view
```bash
dbt docs generate
dbt docs serve
```