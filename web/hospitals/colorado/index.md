# Colorado nonprofit hospital charity care (TY2022)

trove matches 25 nonprofit hospital systems in Colorado across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 24 have both figures reported, and 6 meet the single-facility, same-period criteria for the ranked index.

Among the 6 ranked single-facility hospitals in Colorado, 0 list direct offsetting revenue in IRS line 7a column (d) and 5 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Colorado (6)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 197 | [Saint Joseph Hospital](https://troveproject.com/hospitals/saint-joseph-hospital/index.md) | Denver | $17.5M | $15.4M | −$2.1M | 12% |
| 230 | [Southwest Memorial Hospital](https://troveproject.com/hospitals/southwest-memorial-hospital/index.md) | Cortez | $3.2M | $1.4M | −$1.8M | 55% |
| 310 | [Valley View Hospital](https://troveproject.com/hospitals/valley-view-hospital/index.md) | Glenwood Springs | $7.3M | $6.3M | −$986K | 13% |
| 369 | [Platte Valley Medical Center](https://troveproject.com/hospitals/platte-valley-medical-center/index.md) | Brighton | $3.6M | $3.1M | −$573K | 16% |
| 444 | [Boulder Community Hospital](https://troveproject.com/hospitals/boulder-community-hospital/index.md) | Boulder | $3.0M | $3.2M | +$204K | 6% |
| 477 | [Montrose Memorial Hospital](https://troveproject.com/hospitals/montrose-memorial-hospital/index.md) | Montrose | $1.9M | $1.9M | +$47K | 2% |

## Other matched nonprofit hospital systems in Colorado (19)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Catholic Health Initiatives Colorado](https://troveproject.com/hospitals/#h=840405257) | Colorado Springs | 84-0405257 | 12 | $38.7M | $61.8M | 2023-06-30 |
| [Children's Hospital Colorado](https://troveproject.com/hospitals/#h=840166760) | Aurora | 84-0166760 | 2 | $6.2M | not reported | 2022-12-31 |
| [Portercare Adventist Health System](https://troveproject.com/hospitals/#h=840438224) | Denver | 84-0438224 | 5 | $18.6M | $26.0M | 2023-06-30 |
| [Scl Health - Front Range Inc](https://troveproject.com/hospitals/#h=841103606) | Wheat Ridge | 84-1103606 | 2 | $7.1M | $8.2M | 2022-12-31 |
| [Poudre Valley Hospital](https://troveproject.com/hospitals/#h=841262971) | Ft Collins | 84-1262971 | 1 | $4.1M | $7.3M | 2023-06-30 |
| [Medical Center Of The Rockies](https://troveproject.com/hospitals/#h=43730045) | Loveland | 04-3730045 | 1 | $3.9M | $5.9M | 2023-06-30 |
| [Parkview Medical Center](https://troveproject.com/hospitals/#h=840935136) | Pueblo | 84-0935136 | 1 | $1.4M | $3.3M | 2023-06-30 |
| [St. Marys Hospital & Medical Center](https://troveproject.com/hospitals/#h=840425720) | Grand Junction | 84-0425720 | 1 | $6.8M | $7.4M | 2022-12-31 |
| [Vail Valley Medical Center](https://troveproject.com/hospitals/#h=840563230) | Vail | 84-0563230 | 1 | $668K | $376K | 2023-10-31 |
| [National Jewish Health](https://troveproject.com/hospitals/#h=742044647) | Denver | 74-2044647 | 1 | $79K | $21K | 2023-06-30 |
| [Community Hospital](https://troveproject.com/hospitals/#h=840469270) | Grand Junction | 84-0469270 | 1 | $811K | $1.8M | 2022-12-31 |
| [Uchealth Greeley Hospital](https://troveproject.com/hospitals/#h=822666059) | Greeley | 82-2666059 | 1 | $2.0M | $3.6M | 2023-06-30 |
| [Yampa Valley Medical Center](https://troveproject.com/hospitals/#h=840398876) | Steamboat Springs | 84-0398876 | 1 | $1.5M | $1.9M | 2023-06-30 |
| [Lutheran Hospital Assoc Of The San Luis](https://troveproject.com/hospitals/#h=840255530) | Alamosa | 84-0255530 | 2 | $647K | $1.3M | 2023-06-30 |
| [Longmont United Hospital](https://troveproject.com/hospitals/#h=840460697) | Longmont | 84-0460697 | 1 | $3.2M | $5.7M | 2023-06-30 |
| [Family Health West Hospital](https://troveproject.com/hospitals/#h=840447998) | Fruita | 84-0447998 | 1 | $55K | $43K | 2022-12-31 |
| [Mt. San Rafael Hospital](https://troveproject.com/hospitals/#h=840586742) | Trinidad | 84-0586742 | 1 | $501K | $251K | 2022-12-31 |
| [Arkansas Valley Regl Med Ctr](https://troveproject.com/hospitals/#h=841465990) | La Junta | 84-1465990 | 1 | $246K | $340K | 2023-03-31 |
| [Rio Grande Hospital](https://troveproject.com/hospitals/#h=841276376) | Del Norte | 84-1276376 | 1 | $304K | $179K | 2022-12-31 |

## Query Colorado hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'CO' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/colorado/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
