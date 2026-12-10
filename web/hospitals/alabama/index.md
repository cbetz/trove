# Alabama nonprofit hospital charity care (TY2022)

trove matches 21 nonprofit hospital systems in Alabama across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 20 have both figures reported, and 7 meet the single-facility, same-period criteria for the ranked index.

Among the 7 ranked single-facility hospitals in Alabama, 3 list direct offsetting revenue in IRS line 7a column (d) and 7 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Alabama (7)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 29 | [St Vincents Birmingham](https://troveproject.com/hospitals/st-vincents-birmingham/index.md) | Birmingham | $1.9M | $14.1M | +$12.2M | 86% |
| 49 | [St. Vincents East](https://troveproject.com/hospitals/st-vincents-east/index.md) | Birmingham | $9.0M | $17.8M | +$8.8M | 50% |
| 58 | [Providence Hospital](https://troveproject.com/hospitals/providence-hospital/index.md) | Mobile | $5.7M | $13.6M | +$7.9M | 58% |
| 334 | [Russell Medical Center](https://troveproject.com/hospitals/russell-medical-center/index.md) | Alexander City | $3.0M | $2.2M | −$819K | 27% |
| 403 | [Cullman Regional](https://troveproject.com/hospitals/cullman-regional/index.md) | Cullman | $1.9M | $2.3M | +$367K | 16% |
| 440 | [Marion Regional Medical Center](https://troveproject.com/hospitals/marion-regional-medical-center/index.md) | Hamilton | $1.1M | $1.3M | +$210K | 16% |
| 475 | [Jackson Hospital And Clinic  Inc](https://troveproject.com/hospitals/jackson-hospital-and-clinic-inc/index.md) | Montgomery | $8.8M | $8.9M | +$56K | 1% |

## Other matched nonprofit hospital systems in Alabama (14)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [The Childrens Hospital Of Alabama](https://troveproject.com/hospitals/#h=630307306) | Birmingham | 63-0307306 | 1 | $4.1M | not reported | 2022-12-31 |
| [Mobile Infirmary Medical Center](https://troveproject.com/hospitals/#h=630288856) | Mobile | 63-0288856 | 1 | $7.4M | $2.1M | 2023-03-31 |
| [Gulf Health Hospitals Inc Dba](https://troveproject.com/hospitals/#h=630891904) | Fairhope | 63-0891904 | 2 | $3.5M | $936K | 2023-03-31 |
| [Northeast Alabama Regional Med Ctr](https://troveproject.com/hospitals/#h=636000090) | Anniston | 63-6000090 | 1 | $7.1M | $8.8M | 2023-09-30 |
| [St Vincent's Health System](https://troveproject.com/hospitals/#h=630931008) | Pell City | 63-0931008 | 2 | $1.1M | $6.3M | 2023-06-30 |
| [Baptist Health System Inc](https://troveproject.com/hospitals/#h=630312913) | Birmingham | 63-0312913 | 5 | $4.8M | $49.8M | 2022-12-31 |
| [Russellville Hospital](https://troveproject.com/hospitals/#h=472378825) | Russellville | 47-2378825 | 1 | $30K | $33K | 2022-12-31 |
| [St. Vincents Blount](https://troveproject.com/hospitals/#h=630909073) | Oneonta | 63-0909073 | 1 | $747K | $2.3M | 2023-06-30 |
| [Mizell Memorial Hospital](https://troveproject.com/hospitals/#h=630307951) | Opp | 63-0307951 | 1 | $421K | $376K | 2023-09-30 |
| [Lakeland Community Hospital](https://troveproject.com/hospitals/#h=472367677) | Haleyville | 47-2367677 | 1 | $1.3M | $905K | 2022-12-31 |
| [Atmore Community Hospital](https://troveproject.com/hospitals/#h=631143638) | Atmore | 63-1143638 | 1 | $18K | $20K | 2023-09-30 |
| [Tanner Medical Center Alabama Inc.](https://troveproject.com/hospitals/#h=475348597) | Wedowee | 47-5348597 | 1 | $412K | $1.7M | 2023-06-30 |
| [Community Hospital Inc.](https://troveproject.com/hospitals/#h=630047680) | Tallassee | 63-0047680 | 1 | $141K | $118K | 2023-09-30 |
| [Choctaw General Hospital](https://troveproject.com/hospitals/#h=640655993) | Butler | 64-0655993 | 1 | $738K | $710K | 2022-12-31 |

## Query Alabama hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'AL' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/alabama/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
