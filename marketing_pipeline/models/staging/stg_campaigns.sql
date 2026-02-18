with source as (
    select * from `unified-ion-487802-s1.raw_marketing.raw_campaigns`
)

select
    campaign_id,
    campaign_name,
    channel,
    objective,
    start_date,
    status,
    daily_budget_usd
from source