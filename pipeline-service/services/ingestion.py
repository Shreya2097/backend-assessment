import requests
import dlt
import os
from datetime import datetime
from fastapi import HTTPException

def fetch_all_customers():
    customers = []
    page = 1
    limit = 100
    while True:
        try:
            resp = requests.get(
                "http://mock-server:5000/api/customers",
                params={"page": page, "limit": limit},
                timeout=10
            )
            resp.raise_for_status()
            data = resp.json()
            batch = data.get("data", [])
            # Convert date_of_birth string to Python date object
            for customer in batch:
                if customer.get("date_of_birth"):
                    try:
                        customer["date_of_birth"] = datetime.strptime(
                            customer["date_of_birth"], "%Y-%m-%d"
                        ).date()
                    except Exception:
                        customer["date_of_birth"] = None
            customers.extend(batch)
            if len(batch) < limit:
                break
            page += 1
        except Exception as e:
            print(f"Error fetching from Flask: {e}")
            break
    return customers

def run_ingestion():
    try:
        customers = fetch_all_customers()
        if not customers:
            return 0

        pipeline = dlt.pipeline(
            pipeline_name="customer_ingest",
            destination=dlt.destinations.postgres(os.getenv("DATABASE_URL")),
            dataset_name="public"
        )

        pipeline.run(
            customers,
            table_name="customers",
            write_disposition="merge",
            primary_key="customer_id"
        )

        print(f"✅ Successfully ingested {len(customers)} customer records")
        return len(customers)

    except Exception as e:
        print(f"❌ Ingestion failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))