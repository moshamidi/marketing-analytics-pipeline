with performance as (
    select * from {{ ref('int_campaign_performance') }}
)

select
    date,
    channel,
    sum(spend_usd) as total_spend,
    sum(impressions) as total_impressions,
    sum(clicks) as total_clicks,
    sum(conversions) as total_conversions,
    sum(revenue_usd) as total_revenue,
    case when sum(impressions) > 0 then round(sum(clicks) / sum(impressions), 4) else 0 end as avg_ctr,
    case when sum(clicks) > 0 then round(sum(spend_usd) / sum(clicks), 2) else 0 end as avg_cpc,
    case when sum(spend_usd) > 0 then round(sum(revenue_usd) / sum(spend_usd), 2) else 0 end as roas
from performance
group by 1, 2