with performance as (
    select * from {{ ref('int_campaign_performance') }}
)

select
    channel,
    count(distinct campaign_name) as num_campaigns,
    sum(spend_usd) as total_spend,
    sum(impressions) as total_impressions,
    sum(clicks) as total_clicks,
    sum(conversions) as total_conversions,
    sum(revenue_usd) as total_revenue,
    case when sum(spend_usd) > 0 then round(sum(revenue_usd) / sum(spend_usd), 2) else 0 end as roas,
    round(sum(spend_usd) / count(distinct campaign_name), 2) as avg_spend_per_campaign
from performance
group by 1