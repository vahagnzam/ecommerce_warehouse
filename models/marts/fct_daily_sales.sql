select
    order_date,
    product_category,
    count(*) as total_orders,
    sum(quantity) as total_quantity,
    sum(order_revenue) as total_revenue
from {{ ref('stg_orders') }}
group by 1, 2
order by 1, 2