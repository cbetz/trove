# Hawaii nonprofit hospital charity care (TY2022)

trove matches 7 nonprofit hospital systems in Hawaii across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 6 have both figures reported, and 1 meets the single-facility, same-period criteria for the ranked index.

Among the 1 ranked single-facility hospitals in Hawaii, 0 list direct offsetting revenue in IRS line 7a column (d) and 1 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Hawaii (1)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 273 | [The Queens Medical Center](https://troveproject.com/hospitals/the-queens-medical-center/index.md) | Honolulu | $2.1M | $3.4M | +$1.3M | 39% |

## Other matched nonprofit hospital systems in Hawaii (6)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Hawai'i Pacific Health Group Return](https://troveproject.com/hospitals/#h=383835105) | Honolulu | 38-3835105 | 4 | $4.9M | not reported | 2023-06-30 |
| [Adventist Health Castle](https://troveproject.com/hospitals/#h=990107330) | Kailua | 99-0107330 | 1 | $440K | $1.6M | 2022-12-31 |
| [Kuakini Medical Center](https://troveproject.com/hospitals/#h=990074139) | Honolulu | 99-0074139 | 1 | $3.1M | $56K | 2023-06-30 |
| [North Hawaii Community Hospital](https://troveproject.com/hospitals/#h=990260423) | Kamuelaa | 99-0260423 | 1 | $17K | $305K | 2023-06-30 |
| [Molokai General Hospital](https://troveproject.com/hospitals/#h=990251372) | Kaunakakai | 99-0251372 | 1 | $332K | $130K | 2023-06-30 |
| [Wahiawa General Hospital](https://troveproject.com/hospitals/#h=990269825) | Wahiawa | 99-0269825 | 1 | $195K | $123K | 2023-06-30 |

## Query Hawaii hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'HI' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/hawaii/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
