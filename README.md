# Odoo-Shopify Integration

This project provides a full custom integration between Odoo and Shopify, allowing for seamless synchronization of orders, products, and customer data between the two platforms.

## Project Structure

```
odoo-shopify-integration
├── src
│   ├── odoo
│   │   ├── client.py          # OdooClient class for API requests to Odoo
│   │   └── utils.py           # Utility functions for Odoo data transformation and validation
│   ├── shopify
│   │   ├── client.py          # ShopifyClient class for API interactions with Shopify
│   │   └── utils.py           # Utility functions for Shopify data transformation and validation
│   ├── integration
│   │   ├── sync_orders.py      # Functions to synchronize orders between Odoo and Shopify
│   │   ├── sync_products.py     # Functions to synchronize products between Odoo and Shopify
│   │   └── sync_customers.py    # Functions to synchronize customers between Odoo and Shopify
│   └── types
│       └── index.py            # Type definitions and interfaces for better type checking
├── config
│   ├── odoo_config.json        # Configuration settings for Odoo connection
│   └── shopify_config.json     # Configuration settings for Shopify connection
├── requirements.txt            # Python dependencies required for the project
├── README.md                   # Documentation for the project
└── .env                        # Environment variables for sensitive information
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd odoo-shopify-integration
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Configure your Odoo and Shopify settings in the `config/odoo_config.json` and `config/shopify_config.json` files.

5. Set up your environment variables in the `.env` file.

## Usage

- Use the `src/integration/sync_orders.py` script to synchronize orders between Odoo and Shopify.
- Use the `src/integration/sync_products.py` script to synchronize products.
- Use the `src/integration/sync_customers.py` script to synchronize customer data.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.# odoo-shopify-integration
