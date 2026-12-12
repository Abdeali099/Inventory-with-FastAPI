from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import database_model
from database import engine, session
from models import Product

# REST- Representational State Transfer
# How to start server: uvicorn main:app --reload

# fastapi is a class which is used to create an instance of the FastAPI application
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# create the database tables
database_model.Base.metadata.create_all(bind=engine)

"""
# View the database and tables in terminal using the following command:

sudo -u postgres psql
# \c inventory_management
# \dt

# To view the data in the product table, use the following command:
SELECT * FROM product;

"""

#### Database Initialization ####

products = [
    Product(
        id=1,
        name="Product A",
        description="Description for Product A",
        price=10.99,
        quantity=100,
    ),
    Product(
        id=2,
        name="Product B",
        description="Description for Product B",
        price=19.99,
        quantity=50,
    ),
    Product(
        id=3,
        name="Product C",
        description="Description for Product C",
        price=5.99,
        quantity=200,
    ),
]


def db_init():
    """
    Initialize the database with some sample data.
    """
    db = session()
    try:
        # Check if the products table is empty
        if db.query(database_model.Product).count() == 0:
            # Add sample products to the database
            for product in products:
                db_product = database_model.Product(**product.model_dump())
                db.add(db_product)
            db.commit()
    finally:
        db.close()


# Initialize the database
db_init()


def get_db():
    """
    Get a database session.
    """
    db = session()
    try:
        yield db
    finally:
        db.close()


#### API Endpoints ####


@app.get("/")
def greet():
    return "Hello, welcome to the Inventory API!"


@app.get("/products")
def get_all_products(db: Annotated[Session, Depends(get_db)]):
    """
    Get a list of products.
    """
    return db.query(database_model.Product).all()


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Annotated[Session, Depends(get_db)]):
    """
    Get a product by its ID.
    """
    result = db.query(database_model.Product).filter_by(id=product_id).first()

    if not result:
        # return {"message": f"Product with ID {product_id} not found"}
        raise HTTPException(
            status_code=404, detail=f"Product with ID {product_id} not found"
        )

    return result


@app.post("/products")
def add_product(product: Product, db: Annotated[Session, Depends(get_db)]):
    """
    Add a new product.
    """
    try:
        db_product = database_model.Product(**product.model_dump())
        db.add(db_product)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error adding product: {e!s}")

    return {"message": "Product added successfully", "product": product}


@app.put("/products/{product_id}")
def update_product(
    product_id: int, updated_product: Product, db: Annotated[Session, Depends(get_db)]
):
    """
    Update an existing product.
    """
    product = db.query(database_model.Product).filter_by(id=product_id).first()

    print("Type of product:", type(product))
    print("Type of updated_product:", type(updated_product))
    print("Product:", product)

    if not product:
        raise HTTPException(
            status_code=404, detail=f"Product with ID {product_id} not found"
        )

    try:
        for key, value in updated_product.model_dump().items():
            setattr(product, key, value)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error updating product: {e!s}")

    return {"message": "Product updated successfully", "product": updated_product}


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Annotated[Session, Depends(get_db)]):
    """
    Delete a product by its ID.
    """
    product = db.query(database_model.Product).filter_by(id=product_id).first()

    if not product:
        raise HTTPException(
            status_code=404, detail=f"Product with ID {product_id} not found"
        )

    try:
        db.delete(product)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error deleting product: {e!s}")

    return {"message": "Product deleted successfully", "product": product}
