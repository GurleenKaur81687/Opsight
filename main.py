from fastapi import FastAPI
from fastapi import HTTPException 

# Create the app. The title shows on the /docs page.
app = FastAPI(title="ShopLite")

# Made-up products. Later these will live in a database.
PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Headphones", "price": 2500},
    {"id": 3, "name": "Keyboard", "price": 1800},
]

# Health check: monitoring tools call this to see if the app is alive.
@app.get("/health")
def health():
    return {"status": "ok"}

# Return all products.
@app.get("/products")
def list_products():
    return PRODUCTS

@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")