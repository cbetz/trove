# South Carolina nonprofit hospital charity care (TY2022)

trove matches 22 nonprofit hospital systems in South Carolina across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 20 have both figures reported, and 5 meet the single-facility, same-period criteria for the ranked index.

Among the 5 ranked single-facility hospitals in South Carolina, 5 list direct offsetting revenue in IRS line 7a column (d) and 3 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in South Carolina (5)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 102 | [Bon Secours St. Francis Xavier Hospi](https://troveproject.com/hospitals/bon-secours-st-francis-xavier-hospi/index.md) | Charleston | $10.1M | $15.1M | +$5.0M | 33% |
| 105 | [Roper Hospital  Inc.](https://troveproject.com/hospitals/roper-hospital-inc/index.md) | Charleston | $15.7M | $20.6M | +$4.9M | 24% |
| 163 | [Roper St. Francis Hospital-Berkeley](https://troveproject.com/hospitals/roper-st-francis-hospital-berkeley/index.md) | Summerville | $2.4M | $5.3M | +$2.9M | 55% |
| 188 | [Conway Hospital](https://troveproject.com/hospitals/conway-hospital/index.md) | Conway | $11.2M | $8.9M | −$2.3M | 21% |
| 325 | [Roper St. Francis Mt Pleasant Hospit](https://troveproject.com/hospitals/roper-st-francis-mt-pleasant-hospit/index.md) | Mt Pleasant | $2.4M | $3.2M | +$868K | 27% |

## Other matched nonprofit hospital systems in South Carolina (17)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Prisma Health-Upstate](https://troveproject.com/hospitals/#h=811723202) | Greenville | 81-1723202 | 7 | $109.1M | $143.2M | 2023-09-30 |
| [Lexington Medical Center](https://troveproject.com/hospitals/#h=852276567) | West Columbia | 85-2276567 | 1 | not reported | $42.6M | 2023-09-30 |
| [Prisma Health-Midlands](https://troveproject.com/hospitals/#h=582296052) | Columbia | 58-2296052 | 3 | $46.5M | $63.8M | 2023-09-30 |
| [Mcleod Regional Medical Center](https://troveproject.com/hospitals/#h=570370242) | Florence | 57-0370242 | 1 | $24.7M | $35.6M | 2023-09-30 |
| [St. Francis Hospital Inc](https://troveproject.com/hospitals/#h=582504530) | Greenville | 58-2504530 | 1 | $9.7M | $16.9M | 2022-12-31 |
| [Anmed Health](https://troveproject.com/hospitals/#h=570359174) | Anderson | 57-0359174 | 1 | $17.3M | $16.8M | 2022-12-31 |
| [Mcleod Loris Seacoast Hospital](https://troveproject.com/hospitals/#h=453576100) | Loris | 45-3576100 | 1 | $7.2M | $9.2M | 2023-09-30 |
| [Prisma Health Tuomey Hospital](https://troveproject.com/hospitals/#h=474914917) | Sumter | 47-4914917 | 1 | $8.2M | $10.3M | 2023-09-30 |
| [Georgetown Memorial Hospital](https://troveproject.com/hospitals/#h=570341194) | Georgetown | 57-0341194 | 1 | $3.5M | $4.5M | 2023-09-30 |
| [Waccamaw Community Hospital](https://troveproject.com/hospitals/#h=43633263) | Murrells Inlet | 04-3633263 | 1 | $1.8M | $3.0M | 2023-09-30 |
| [Mcleod Health Clarendon](https://troveproject.com/hospitals/#h=812772554) | Manning | 81-2772554 | 1 | $1.6M | $3.2M | 2023-09-30 |
| [Mcleod Health Cheraw](https://troveproject.com/hospitals/#h=473712858) | Cheraw | 47-3712858 | 1 | $395K | $3.3M | 2023-09-30 |
| [Mcleod Medical Center - Dillon](https://troveproject.com/hospitals/#h=510473471) | Dillon | 51-0473471 | 1 | $224K | $3.8M | 2023-09-30 |
| [Cannon Memorial Hospital](https://troveproject.com/hospitals/#h=570342027) | Pickens | 57-0342027 | 1 | $638K | $1.4M | 2022-12-31 |
| [Hampton Regional Medical Center](https://troveproject.com/hospitals/#h=571017988) | Varnville | 57-1017988 | 1 | $713K | $662K | 2023-09-30 |
| [Edgefield County Healthcare](https://troveproject.com/hospitals/#h=830893719) | Edgefield | 83-0893719 | 1 | $171K | $171K | 2023-09-30 |
| [Williamsburg Regional Hospital](https://troveproject.com/hospitals/#h=570468486) | Kingstree | 57-0468486 | 1 | $270K | not reported | 2023-09-30 |

## Query South Carolina hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'SC' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/south-carolina/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
