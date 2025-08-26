import requests
from odoo.client import OdooClient
from shopify.client import ShopifyClient

def sync_customers(odoo_client: OdooClient, shopify_client: ShopifyClient):
    # Fetch customers from Odoo
    odoo_customers = odoo_client.get_customers()
    
    for customer in odoo_customers:
        # Check if customer exists in Shopify
        shopify_customer = shopify_client.get_customer_by_email(customer['email'])
        
        if shopify_customer:
            # Update existing customer in Shopify
            shopify_client.update_customer(shopify_customer['id'], customer)
        else:
            # Create new customer in Shopify
            shopify_client.create_customer(customer)

    # Fetch customers from Shopify
    shopify_customers = shopify_client.get_all_customers()
    
    for customer in shopify_customers:
        # Check if customer exists in Odoo
        odoo_customer = odoo_client.get_customer_by_email(customer['email'])
        
        if odoo_customer:
            # Update existing customer in Odoo
            odoo_client.update_customer(odoo_customer['id'], customer)
        else:
            # Create new customer in Odoo
            odoo_client.create_customer(customer)