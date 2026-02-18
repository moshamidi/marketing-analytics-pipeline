import pandas as pd
import numpy as np
from google.cloud import bigquery
from datetime import datetime, timedelta
import os

# --- CONFIG ---
PROJECT_ID = "unified-ion-487802-s1"
DATASET_ID = "raw_marketing"
KEY_PATH = r"C:\Users\musta\dbt-keys\unified-ion-487802-s1-826cde9b3537.json"

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = KEY_PATH
client = bigquery.Client(project=PROJECT_ID)

# --- CREATE DATASET IF NOT EXISTS ---
dataset_ref = f"{PROJECT_ID}.{DATASET_ID}"
try:
    client.get_dataset(dataset_ref)
    print(f"Dataset {DATASET_ID} already exists.")
except:
    dataset = bigquery.Dataset(dataset_ref)
    dataset.location = "US"
    client.create_dataset(dataset)
    print(f"Created dataset {DATASET_ID}.")

# --- GENERATE MOCK DATA ---
np.random.seed(42)
date_range = pd.date_range(start="2024-01-01", end="2024-12-31", freq="D")
channels = ["google_ads", "facebook_ads", "ga4_organic"]
campaigns = {
    "google_ads": ["Brand_Search", "Generic_Search", "Shopping", "Display_Retargeting"],
    "facebook_ads": ["Lookalike_US", "Interest_Fitness", "Retargeting_Cart", "Video_Awareness"],
    "ga4_organic": ["SEO_Blog", "SEO_Landing", "Direct", "Referral"]
}

# --- TABLE 1: raw_ad_spend ---
print("Generating raw_ad_spend...")
ad_spend_rows = []
for date in date_range:
    for channel in ["google_ads", "facebook_ads"]:
        for campaign in campaigns[channel]:
            spend = round(np.random.uniform(50, 500) * (1 + 0.1 * np.sin(date.month)), 2)
            impressions = int(spend * np.random.uniform(80, 200))
            clicks = int(impressions * np.random.uniform(0.01, 0.05))
            ad_spend_rows.append({
                "date": date.strftime("%Y-%m-%d"),
                "channel": channel,
                "campaign_name": campaign,
                "spend_usd": spend,
                "impressions": impressions,
                "clicks": clicks
            })

df_ad_spend = pd.DataFrame(ad_spend_rows)

# --- TABLE 2: raw_campaigns ---
print("Generating raw_campaigns...")
campaign_rows = []
campaign_id = 1000
for channel in channels:
    for campaign in campaigns[channel]:
        campaign_rows.append({
            "campaign_id": campaign_id,
            "campaign_name": campaign,
            "channel": channel,
            "objective": np.random.choice(["conversions", "traffic", "awareness", "engagement"]),
            "start_date": "2024-01-01",
            "status": np.random.choice(["active", "active", "active", "paused"]),
            "daily_budget_usd": round(np.random.uniform(100, 1000), 2)
        })
        campaign_id += 1

df_campaigns = pd.DataFrame(campaign_rows)

# --- TABLE 3: raw_conversions ---
print("Generating raw_conversions...")
conversion_rows = []
conversion_id = 5000
for date in date_range:
    for channel in channels:
        for campaign in campaigns[channel]:
            num_conversions = np.random.poisson(lam=3 if channel != "ga4_organic" else 5)
            for _ in range(num_conversions):
                conversion_rows.append({
                    "conversion_id": conversion_id,
                    "date": date.strftime("%Y-%m-%d"),
                    "channel": channel,
                    "campaign_name": campaign,
                    "conversion_type": np.random.choice(["purchase", "signup", "lead", "add_to_cart"]),
                    "revenue_usd": round(np.random.uniform(10, 200), 2) if np.random.random() > 0.3 else 0
                })
                conversion_id += 1

df_conversions = pd.DataFrame(conversion_rows)

# --- LOAD TO BIGQUERY ---
def load_table(df, table_name):
    table_id = f"{PROJECT_ID}.{DATASET_ID}.{table_name}"
    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    print(f"Loaded {len(df)} rows into {table_id}")

load_table(df_ad_spend, "raw_ad_spend")
load_table(df_campaigns, "raw_campaigns")
load_table(df_conversions, "raw_conversions")

print("\nDone! All 3 raw tables loaded to BigQuery.")