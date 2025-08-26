# File: /odoo-shopify-integration/odoo-shopify-integration/src/integration/sync_orders.py

import json
from odoo.client import OdooClient
from shopify.client import ShopifyClient

def fetch_odoo_orders(odoo_client: OdooClient):
    orders = odoo_client.get_orders()
    return orders

def fetch_shopify_orders(shopify_client: ShopifyClient):
    orders = shopify_client.get_orders()
    return orders

def sync_orders(odoo_client: OdooClient, shopify_client: ShopifyClient):
    odoo_orders = fetch_odoo_orders(odoo_client)
    shopify_orders = fetch_shopify_orders(shopify_client)

    for order in odoo_orders:
        if not order_exists_in_shopify(order, shopify_orders):
            shopify_client.create_order(order)

    for order in shopify_orders:
        if not order_exists_in_odoo(order, odoo_orders):
            odoo_client.create_order(order)

def order_exists_in_shopify(order, shopify_orders):
    return any(o['id'] == order['id'] for o in shopify_orders)

def order_exists_in_odoo(order, odoo_orders):
    return any(o['id'] == order['id'] for o in odoo_orders)