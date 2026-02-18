with performance as (
    select * from {{ ref('int_campaign_performance') }}
)

select
    campaign_name,
    channel,
    sum(spend_usd) as total_spend,
    sum(revenue_usd) as total_revenue,
    sum(conversions) as total_conversions,
    case when sum(spend_usd) > 0 then round(sum(revenue_usd) / sum(spend_usd), 2) else 0 end as roas,
    case when sum(conversions) > 0 then round(sum(spend_usd) / sum(conversions), 2) else 0 end as cpa
from performance
group by 1, 2