from fastapi import FastAPI

import database_model
from database import engine, session
from models import Product

# REST- Representational State Transfer
# How to start server: uvicorn main:app --reload

# fastapi is a class which is used to create an instance of the FastAPI application
app = FastAPI()

# create the database tables
database_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Hello, welcome to the Inventory API!"

@app.get("/products")
def get_products():
    """
    Get a list of products."""
    return [
        Product(id=1, name="Product A", description="Description for Product A", price=10.99, quantity=100),
        Product(id=2, name="Product B", description="Description for Product B", price=19.99, quantity=50),
        Product(id=3, name="Product C", description="Description for Product C", price=5.99, quantity=200),
    ]