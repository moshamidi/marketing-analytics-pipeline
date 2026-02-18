with ad_spend as (
    select * from {{ ref('stg_ad_spend') }}
),

campaigns as (
    select * from {{ ref('stg_campaigns') }}
),

conversions as (
    select
        date,
        channel,
        campaign_name,
        count(conversion_id) as total_conversions,
        sum(revenue_usd) as total_revenue
    from {{ ref('stg_conversions') }}
    group by 1, 2, 3
)

select
    a.date,
    a.channel,
    a.campaign_name,
    c.campaign_id,
    c.objective,
    c.status,
    a.spend_usd,
    a.impressions,
    a.clicks,
    a.ctr,
    coalesce(cv.total_conversions, 0) as conversions,
    coalesce(cv.total_revenue, 0) as revenue_usd,
    case when a.clicks > 0 then round(a.spend_usd / a.clicks, 2) else 0 end as cost_per_click,
    case when coalesce(cv.total_conversions, 0) > 0 then round(a.spend_usd / cv.total_conversions, 2) else 0 end as cost_per_conversion
from ad_spend a
left join campaigns c on a.campaign_name = c.campaign_name and a.channel = c.channel
left join conversions cv on a.date = cv.date and a.campaign_name = cv.campaign_name and a.channel = cv.channel