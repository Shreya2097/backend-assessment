from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
import os
import sys

# Ensure all modules can be imported
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import init_db, get_db
from models.customer import Customer
from services.ingestion import run_ingestion

app = FastAPI(title="Customer Ingestion Pipeline")

@app.on_event("startup")
def startup_event():
    init_db()

@app.post("/api/ingest")
def ingest():
    try:
        records = run_ingestion()
        return {"status": "success", "records_processed": records}
    except Exception as e:
        print(f"Ingestion error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customers")
def get_customers(page: int = Query(1, gt=0), limit: int = Query(10, gt=0), db: Session = Depends(get_db)):
    offset = (page - 1) * limit
    customers = db.query(Customer).offset(offset).limit(limit).all()
    total = db.query(Customer).count()
    data = [{k: v for k, v in vars(c).items() if not k.startswith('_')} for c in customers]
    return {"data": data, "total": total, "page": page, "limit": limit}

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {k: v for k, v in vars(customer).items() if not k.startswith('_')}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)