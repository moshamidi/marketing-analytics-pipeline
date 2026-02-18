with source as (
    select * from `unified-ion-487802-s1.raw_marketing.raw_ad_spend`
)

select
    date,
    channel,
    campaign_name,
    spend_usd,
    impressions,
    clicks,
    case when impressions > 0 then round(clicks / impressions, 4) else 0 end as ctr
from source