select
    order_id,
    order_date,
    customer_id,
    product_category,
    quantity,
    price,
    order_revenue
from {{ ref('stg_orders') }}