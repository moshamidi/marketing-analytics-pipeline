with source as (
    select * from `unified-ion-487802-s1.raw_marketing.raw_conversions`
)

select
    conversion_id,
    date,
    channel,
    campaign_name,
    conversion_type,
    revenue_usd
from source