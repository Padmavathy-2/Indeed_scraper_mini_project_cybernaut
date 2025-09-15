from apify_client import ApifyClient
import pandas as pd
import json
from datetime import datetime

APIFY_API_TOKEN = "apify_api_mPlbeaa5gmeXSlkH7HWJ53ROmOQmko08khk5"

def scrape_indeed(positions, location, country="US", max_items=10):
    client = ApifyClient(APIFY_API_TOKEN)
    all_jobs = []

    for position in positions:
        run = client.actor("misceres/indeed-scraper").call(run_input={
            "country": country,
            "position": position,
            "location": location,
            "maxItems": max_items,
            "followApplyRedirects": False,
            "parseCompanyDetails": False,
            "saveOnlyUniqueItems": True
        })

        dataset = client.dataset(run["defaultDatasetId"])
        jobs = [item for item in dataset.iterate_items()]

        for job in jobs:
            job["scraped_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        all_jobs.extend(jobs)

    # Save JSON
    with open("indeed_jobs.json", "w", encoding="utf-8") as f:
        json.dump(all_jobs, f, indent=4, ensure_ascii=False)

    # Save Excel
    df = pd.DataFrame(all_jobs)
    df.to_excel("indeed_jobs.xlsx", index=False)

    return all_jobs
