# Connecticut nonprofit hospital charity care (TY2022)

trove matches 26 nonprofit hospital systems in Connecticut across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 21 have both figures reported, and 8 meet the single-facility, same-period criteria for the ranked index.

Among the 8 ranked single-facility hospitals in Connecticut, 5 list direct offsetting revenue in IRS line 7a column (d) and 6 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Connecticut (8)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Yale New Haven Hospital](https://troveproject.com/hospitals/yale-new-haven-hospital/index.md) | New Haven | $113.1M | $35.6M | −$77.5M | 69% |
| 13 | [Greenwich Hospital](https://troveproject.com/hospitals/greenwich-hospital/index.md) | Greenwich | $23.6M | $4.0M | −$19.6M | 83% |
| 19 | [Lawrence & Memorial Hospital](https://troveproject.com/hospitals/lawrence-memorial-hospital/index.md) | New London | $21.1M | $4.8M | −$16.3M | 77% |
| 26 | [Bridgeport Hospital](https://troveproject.com/hospitals/bridgeport-hospital/index.md) | Bridgeport | $32.7M | $19.5M | −$13.2M | 40% |
| 203 | [Saint Francis Hospital](https://troveproject.com/hospitals/saint-francis-hospital-ct/index.md) | Hartford | $3.9M | $5.9M | +$2.0M | 34% |
| 333 | [St. Vincents Medical Center](https://troveproject.com/hospitals/st-vincents-medical-center/index.md) | Bridgeport | $12.0M | $11.1M | −$819K | 7% |
| 358 | [The Griffin Hospital](https://troveproject.com/hospitals/the-griffin-hospital/index.md) | Derby | $2.2M | $1.6M | −$651K | 29% |
| 429 | [Middlesex Hospital](https://troveproject.com/hospitals/middlesex-hospital/index.md) | Middletown | $1.6M | $1.8M | +$271K | 15% |

## Other matched nonprofit hospital systems in Connecticut (18)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Hartford Hospital](https://troveproject.com/hospitals/#h=60646668) | Hartford | 06-0646668 | 1 | $21.5M | $24.4M | 2023-09-30 |
| [Danbury Hospital](https://troveproject.com/hospitals/#h=60646597) | Danbury | 06-0646597 | 1 | $8.9M | $7.7M | 2023-09-30 |
| [The Stamford Hospital](https://troveproject.com/hospitals/#h=60646917) | Stamford  Ct 06904 | 06-0646917 | 1 | $9.8M | $7.3M | 2023-09-30 |
| [The Hospital Of Central Connecticut](https://troveproject.com/hospitals/#h=60646768) | New Britain | 06-0646768 | 1 | $6.0M | $7.2M | 2023-09-30 |
| [The William W. Backus Hospital](https://troveproject.com/hospitals/#h=60250773) | Norwich | 06-0250773 | 1 | $4.5M | $5.3M | 2023-09-30 |
| [Connecticut Childrens Medical Center](https://troveproject.com/hospitals/#h=60646755) | Hartford | 06-0646755 | 1 | $766K | not reported | 2023-09-30 |
| [Midstate Medical Center](https://troveproject.com/hospitals/#h=60646715) | Meriden | 06-0646715 | 1 | $4.9M | $4.9M | 2023-09-30 |
| [Norwalk Hospital](https://troveproject.com/hospitals/#h=66068853) | Norwalk | 06-6068853 | 1 | $8.8M | $7.3M | 2023-09-30 |
| [St. Marys Hospital](https://troveproject.com/hospitals/#h=60646844) | Waterbury | 06-0646844 | 1 | $519K | $3.4M | 2023-09-30 |
| [Charlotte Hungerford Hospital](https://troveproject.com/hospitals/#h=60646678) | Torrington | 06-0646678 | 1 | $1.7M | $2.0M | 2023-09-30 |
| [Bristol Hospital Inc](https://troveproject.com/hospitals/#h=60646559) | Bristol | 06-0646559 | 1 | $2.1M | $43K | 2023-09-30 |
| [Day Kimball Hospital](https://troveproject.com/hospitals/#h=60646599) | Putnam | 06-0646599 | 1 | $263K | not reported | 2023-09-30 |
| [Windham Community Memorial Hospital](https://troveproject.com/hospitals/#h=60646966) | Willimantic | 06-0646966 | 1 | $1.8M | $2.0M | 2023-09-30 |
| [Sharon Hospital](https://troveproject.com/hospitals/#h=815056290) | Sharon | 81-5056290 | 1 | $1.1M | $941K | 2023-09-30 |
| [Johnson Memorial Hospital Inc.](https://troveproject.com/hospitals/#h=475676956) | Stafford Springs | 47-5676956 | 1 | $170K | $571K | 2023-09-30 |
| [Masonicare Health Center](https://troveproject.com/hospitals/#h=60655131) | Wallingford | 06-0655131 | 1 | $0 | not reported | 2023-09-30 |
| [The Connecticut Hospice Inc.](https://troveproject.com/hospitals/#h=60878822) | Branford | 06-0878822 | 1 | not reported | not reported | 2023-09-30 |
| [Hebrew Home & Hospital](https://troveproject.com/hospitals/#h=60646672) | West Hartford | 06-0646672 | 1 | not reported | not reported | 2023-09-30 |

## Query Connecticut hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'CT' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/connecticut/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
