# Digital Subscription Manager

A standalone Odoo 11 module to manage digital products, customers, subscriptions, invoices, and payments without dependencies on standard Odoo modules.

## Features

- **Product Management**: Create and manage digital products with pricing and delivery methods
- **Customer Management**: Store customer information including contact details and billing address
- **Subscription Management**: Full subscription lifecycle with start, pause, and cancellation workflows
- **Invoice Automation**: Automatic invoice generation based on subscription periods
- **Payment Processing**: Record payments and automatically reconcile with invoices
- **Cron Jobs**: Automated invoice generation and overdue status checking
- **Security**: Three user groups with granular permissions (Manager, Billing User, Viewer)

## Models

### Product Digital (`product.digital`)
- `name`: Product name
- `code`: Unique product code
- `price`: Unit price
- `description`: Product description
- `delivery_method`: Method of delivery (download, streaming, API access)

### Customer Partner (`customer.partner`)
- `name`: Customer name
- `email`: Email address
- `phone`: Phone number
- `billing_address`: Billing address

### Subscription Order (`subscription.order`)
- `reference`: Unique subscription reference
- `customer_id`: Associated customer
- `product_id`: Associated digital product
- `start_date`: Subscription start date
- `end_date`: Subscription end date
- `period_months`: Billing period in months
- `recurring_price`: Price charged each period
- `status`: Subscription status (draft, active, paused, cancelled)

### Subscription Invoice (`subscription.invoice`)
- `ref`: Invoice reference
- `subscription_id`: Associated subscription
- `date_invoice`: Invoice date
- `amount_total`: Total invoice amount
- `status`: Invoice status (open, paid, overdue)

### Payment Record (`payment.record`)
- `ref`: Payment reference
- `invoice_id`: Associated invoice
- `date`: Payment date
- `amount`: Payment amount
- `payment_method`: Payment method used

## Installation

1. Copy the `digital_subscription` folder to your Odoo `custom_addons` directory
2. Restart your Odoo server
3. Go to Apps and update the Apps list
4. Search for "Digital Subscription Manager" and install the module

## Usage

### Creating a Digital Product
1. Go to Digital Subscriptions → Products → Digital Products
2. Click "Create" and fill in product details
3. Save the product

### Creating a Customer
1. Go to Digital Subscriptions → Customers → Customer Partners
2. Click "Create" and fill in customer details
3. Save the customer

### Creating a Subscription
1. Go to Digital Subscriptions → Subscriptions → Subscription Orders
2. Click "Create" and select customer and product
3. Set start date, period, and price
4. Click "Confirm" to activate the subscription

### Invoice Management
- Invoices are automatically generated based on subscription periods via cron job
- Invoices can also be manually created if needed
- Go to Digital Subscriptions → Invoices to view and manage invoices

### Payment Recording
1. Go to Digital Subscriptions → Payments → Payment Records
2. Click "Create" and select the invoice to pay
3. Enter payment amount and method
4. Save - invoice status will automatically update if fully paid

## Cron Jobs

The module includes two automated cron jobs:
1. **Generate Invoices**: Runs daily to create invoices for active subscriptions
2. **Check Overdue Invoices**: Runs daily to mark overdue invoices

## Security Groups

1. **Subscription Manager**: Full access to all features
2. **Billing User**: Can manage invoices and payments, read-only access to other data
3. **Viewer**: Read-only access to all data

## Demo Data

The module includes sample data for testing:
- 3 digital products
- 3 customers
- 2 subscriptions (1 active, 1 paused)
- 2 invoices
- 1 payment record

## Sequences

The module defines three sequences:
- `SUB####` for subscription orders
- `INV-SUB####` for invoices
- `PAY####` for payment records

## Workflow

1. Create products and customers
2. Create subscription orders
3. Subscriptions generate invoices automatically
4. Record payments to reconcile invoices
5. Manage subscription status (pause/cancel as needed)

## Customization

The module is designed to be standalone and can be customized without affecting other parts of your Odoo installation.