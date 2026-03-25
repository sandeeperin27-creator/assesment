from fastapi import FastAPI, HTTPException
from database import Base, engine, SessionLocal
from models.customer import Customer
from services.ingestion import fetch_all_customers

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/api/ingest")
def ingest():
    db = SessionLocal()
    customers = fetch_all_customers()
    count = 0

    for c in customers:
        existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

        if existing:
            for key, value in c.items():
                setattr(existing, key, value)
        else:
            db.add(Customer(**c))

        count += 1

    db.commit()
    db.close()

    return {"status": "success", "records_processed": count}


@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()
    query = db.query(Customer)

    total = query.count()
    data = query.offset((page-1)*limit).limit(limit).all()

    return {
        "data": [c.__dict__ for c in data],
        "total": total,
        "page": page,
        "limit": limit
    }


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()
    customer = db.query(Customer).filter_by(customer_id=customer_id).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Not found")

    return customer.__dict__