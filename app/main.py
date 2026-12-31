from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="FastAPI Docker CI/CD Demo", version="0.1.0")

ITEMS: list[dict] = []


class ItemIn(BaseModel):
    name: str
    quantity: int = 1


@app.get("/health")
def healthcheck():
    return {"status": "healthy"}


@app.get("/items")
def list_items():
    return {"count": len(ITEMS), "items": ITEMS}


@app.post("/items", status_code=201)
def create_item(item: ItemIn):
    record = {"id": len(ITEMS) + 1, "name": item.name, "quantity": item.quantity}
    ITEMS.append(record)
    return record
