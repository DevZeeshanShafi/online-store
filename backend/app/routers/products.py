from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

# Pydantic model for product (in-memory usage)
class ProductIn(BaseModel):
    name: str
    price: float
    description: Optional[str] = None
    image_url: Optional[str] = None

class Product(ProductIn):
    id: int

# simple in-memory list (will be replaced by DB later)
_products: List[Product] = [
    Product(id=1, name="Smartphone", price=75000, description="A nice phone"),
    Product(id=2, name="Laptop", price=150000, description="Fast laptop"),
    Product(id=3, name="Headphones", price=5000, description="Good sound"),
]

_next_id = max(p.id for p in _products) + 1

@router.get("/", response_model=List[Product])
def get_products():
    return _products

@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    for p in _products:
        if p.id == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

@router.post("/", response_model=Product)
def create_product(product_in: ProductIn):
    global _next_id
    new = Product(id=_next_id, **product_in.dict())
    _products.append(new)
    _next_id += 1
    return new

@router.delete("/{product_id}")
def delete_product(product_id: int):
    for i, p in enumerate(_products):
        if p.id == product_id:
            _products.pop(i)
            return {"detail": "Product deleted"}
    raise HTTPException(status_code=404, detail="Product not found")
