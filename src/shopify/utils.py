def transform_order_data(order):
    # Transform order data from Shopify to Odoo format
    return {
        'name': order.get('name'),
        'amount_total': order.get('total_price'),
        'currency_id': order.get('currency'),
        'date_order': order.get('created_at'),
        'line_ids': [
            {
                'product_id': line.get('product_id'),
                'product_uom_qty': line.get('quantity'),
                'price_unit': line.get('price'),
            }
            for line in order.get('line_items', [])
        ]
    }

def validate_order_data(order):
    # Validate order data before sending to Odoo
    required_fields = ['name', 'amount_total', 'currency_id', 'date_order']
    for field in required_fields:
        if field not in order:
            raise ValueError(f"Missing required field: {field}")
    return True

def transform_product_data(product):
    # Transform product data from Shopify to Odoo format
    return {
        'name': product.get('title'),
        'list_price': product.get('variants', [{}])[0].get('price'),
        'type': 'product',
        'default_code': product.get('id'),
    }

def validate_product_data(product):
    # Validate product data before sending to Odoo
    required_fields = ['name', 'list_price']
    for field in required_fields:
        if field not in product:
            raise ValueError(f"Missing required field: {field}")
    return True

def transform_customer_data(customer):
    # Transform customer data from Shopify to Odoo format
    return {
        'name': customer.get('first_name') + ' ' + customer.get('last_name'),
        'email': customer.get('email'),
        'phone': customer.get('phone'),
    }

def validate_customer_data(customer):
    # Validate customer data before sending to Odoo
    required_fields = ['name', 'email']
    for field in required_fields:
        if field not in customer:
            raise ValueError(f"Missing required field: {field}")
    return True