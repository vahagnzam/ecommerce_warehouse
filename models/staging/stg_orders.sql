select
    order_id::integer as order_id,
    order_date::date as order_date,
    customer_id:: integer as customer_id,
    product_category,
    quantity::integer as quantity,
    price::numeric as price,
    (quantity::numeric * price::numeric) as order_revenue
from raw.raw_orders