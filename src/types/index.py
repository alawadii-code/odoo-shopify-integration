# This file exports type definitions and interfaces used throughout the project for better type checking and code clarity.

from typing import TypedDict, List, Optional

class OdooModel(TypedDict):
    id: int
    name: str
    # Add other fields as necessary

class ShopifyProduct(TypedDict):
    id: int
    title: str
    price: float
    # Add other fields as necessary

class ShopifyOrder(TypedDict):
    id: int
    customer_id: int
    total_price: float
    # Add other fields as necessary

class ShopifyCustomer(TypedDict):
    id: int
    email: str
    first_name: str
    last_name: str
    # Add other fields as necessary

class SyncResult(TypedDict):
    success: bool
    message: str
    data: Optional[List[OdooModel]]  # or other relevant data types
