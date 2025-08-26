import json
from odoo.client import OdooClient
from shopify.client import ShopifyClient

def sync_products(odoo_client: OdooClient, shopify_client: ShopifyClient):
    odoo_products = odoo_client.get_products()
    shopify_products = shopify_client.get_products()

    for odoo_product in odoo_products:
        shopify_product = next((p for p in shopify_products if p['id'] == odoo_product['id']), None)
        if shopify_product:
            update_shopify_product(shopify_client, odoo_product)
        else:
            create_shopify_product(shopify_client, odoo_product)

    for shopify_product in shopify_products:
        odoo_product = next((p for p in odoo_products if p['id'] == shopify_product['id']), None)
        if not odoo_product:
            create_odoo_product(odoo_client, shopify_product)

def update_shopify_product(shopify_client: ShopifyClient, product_data):
    shopify_client.update_product(product_data['id'], product_data)

def create_shopify_product(shopify_client: ShopifyClient, product_data):
    shopify_client.create_product(product_data)

def create_odoo_product(odoo_client: OdooClient, product_data):
    odoo_client.create_product(product_data)