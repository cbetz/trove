# Washington nonprofit hospital charity care (TY2022)

trove matches 22 nonprofit hospital systems in Washington across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 17 have both figures reported, and 8 meet the single-facility, same-period criteria for the ranked index.

Among the 8 ranked single-facility hospitals in Washington, 0 list direct offsetting revenue in IRS line 7a column (d) and 7 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Washington (8)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 136 | [Kadlec Regional Medical Center](https://troveproject.com/hospitals/kadlec-regional-medical-center/index.md) | Richland | $15.0M | $11.2M | −$3.7M | 25% |
| 140 | [Harrison Medical Center](https://troveproject.com/hospitals/harrison-medical-center/index.md) | Bremerton | $2.6M | $6.2M | +$3.6M | 59% |
| 215 | [Legacy Salmon Creek Hospital](https://troveproject.com/hospitals/legacy-salmon-creek-hospital/index.md) | Vancouver | $7.1M | $9.0M | +$1.9M | 21% |
| 252 | [Yakima Valley Memorial Hospital](https://troveproject.com/hospitals/yakima-valley-memorial-hospital/index.md) | Yakima | $9.1M | $10.7M | +$1.6M | 15% |
| 309 | [Swedish Edmonds](https://troveproject.com/hospitals/swedish-edmonds/index.md) | Edmonds | $6.9M | $7.9M | +$993K | 13% |
| 320 | [Overlake Hospital Medical Center](https://troveproject.com/hospitals/overlake-hospital-medical-center/index.md) | Bellevue | $4.7M | $3.8M | −$904K | 19% |
| 376 | [Wenatchee Valley Hospital](https://troveproject.com/hospitals/wenatchee-valley-hospital/index.md) | Wenatchee | $2.8M | $2.3M | −$535K | 19% |
| 398 | [Central Washington Hospital](https://troveproject.com/hospitals/central-washington-hospital/index.md) | Wenatchee | $4.6M | $4.2M | −$391K | 9% |

## Other matched nonprofit hospital systems in Washington (14)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Providence Health & Services -](https://troveproject.com/hospitals/#h=510216586) | Spokane | 51-0216586 | 12 | $75.6M | $62.2M | 2022-12-31 |
| [Kfh - Washington](https://troveproject.com/hospitals/#h=910511770) | Seattle | 91-0511770 | 1 | $22.3M | not reported | 2022-12-31 |
| [Multicare Health System](https://troveproject.com/hospitals/#h=911352172) | Tacoma | 91-1352172 | 8 | $52.6M | not reported | 2022-12-31 |
| [Peacehealth](https://troveproject.com/hospitals/#h=910939479) | Vancouver | 91-0939479 | 10 | $54.0M | $68.7M | 2023-06-30 |
| [Swedish Health Services](https://troveproject.com/hospitals/#h=910433740) | Seattle | 91-0433740 | 3 | $29.1M | $23.5M | 2022-12-31 |
| [Seattle Childrens Hospital](https://troveproject.com/hospitals/#h=910564748) | Seattle | 91-0564748 | 1 | $13.8M | not reported | 2023-09-30 |
| [Fred Hutchinson Cancer Center](https://troveproject.com/hospitals/#h=911935159) | Seattle | 91-1935159 | 1 | $10.9M | not reported | 2023-06-30 |
| [Franciscan Health System](https://troveproject.com/hospitals/#h=910564491) | Tacoma | 91-0564491 | 5 | $20.9M | $31.3M | 2023-06-30 |
| [Virginia Mason Medical Center](https://troveproject.com/hospitals/#h=910565539) | Seattle | 91-0565539 | 1 | $6.6M | $5.8M | 2023-06-30 |
| [Tri-state Memorial Hospital](https://troveproject.com/hospitals/#h=910545036) | Clarkston | 91-0545036 | 1 | $1.1M | $2.6M | 2022-12-31 |
| [Grays Harbor Community Hospital](https://troveproject.com/hospitals/#h=910568304) | Aberdeen | 91-0568304 | 1 | $1.2M | $341K | 2022-12-31 |
| [Astria Sunnyside Hospital](https://troveproject.com/hospitals/#h=911286274) | Sunnyside | 91-1286274 | 1 | $1.3M | not reported | 2022-12-31 |
| [Enumclaw Regional Hospital Dba Seh](https://troveproject.com/hospitals/#h=910715805) | Enumclaw | 91-0715805 | 1 | $811K | $1.4M | 2023-06-30 |
| [Toppenish Community Hospital](https://troveproject.com/hospitals/#h=814670687) | Toppenish | 81-4670687 | 1 | $387K | $479K | 2022-12-31 |

## Query Washington hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'WA' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/washington/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
