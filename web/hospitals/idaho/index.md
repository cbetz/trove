# Idaho nonprofit hospital charity care (TY2022)

trove matches 15 nonprofit hospital systems in Idaho across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 14 have both figures reported, and 3 meet the single-facility, same-period criteria for the ranked index.

Among the 3 ranked single-facility hospitals in Idaho, 0 list direct offsetting revenue in IRS line 7a column (d) and 2 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Idaho (3)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 118 | [Gritman Medical Center](https://troveproject.com/hospitals/gritman-medical-center/index.md) | Moscow | $1.1M | $5.6M | +$4.5M | 80% |
| 378 | [St. Lukes Nampa Medical Center](https://troveproject.com/hospitals/st-lukes-nampa-medical-center/index.md) | Nampa | $3.8M | $4.3M | +$506K | 12% |
| 470 | [St. Lukes Wood River Medical Center](https://troveproject.com/hospitals/st-lukes-wood-river-medical-center/index.md) | Ketchum | $1.9M | $1.9M | −$68K | 4% |

## Other matched nonprofit hospital systems in Idaho (12)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [St Luke's Regional Medical Center Ltd](https://troveproject.com/hospitals/#h=820161600) | Boise | 82-0161600 | 2 | $18.6M | $19.8M | 2023-09-30 |
| [St. Alphonsus Regional Med Center](https://troveproject.com/hospitals/#h=820200895) | Boise | 82-0200895 | 1 | $11.0M | $14.0M | 2023-06-30 |
| [St Luke's Magic Valley Regional Medical](https://troveproject.com/hospitals/#h=562570686) | Twin Falls | 56-2570686 | 2 | $10.5M | $11.9M | 2023-09-30 |
| [St. Alphonsus Medical Center - Namp](https://troveproject.com/hospitals/#h=820200896) | Nampa | 82-0200896 | 1 | $4.4M | $6.2M | 2023-06-30 |
| [Bmh Inc](https://troveproject.com/hospitals/#h=205126945) | Blackfoot | 20-5126945 | 2 | $740K | not reported | 2022-12-31 |
| [Bonner General Hospital](https://troveproject.com/hospitals/#h=820207116) | Sandpoint | 82-0207116 | 1 | $255K | $511K | 2022-12-31 |
| [North Canyon Medical Center](https://troveproject.com/hospitals/#h=261938641) | Gooding | 26-1938641 | 1 | $137K | $206K | 2023-09-30 |
| [St. Lukes Mccall](https://troveproject.com/hospitals/#h=273311774) | Mccall | 27-3311774 | 1 | $740K | $856K | 2023-09-30 |
| [Teton Valley Hospital](https://troveproject.com/hospitals/#h=454551946) | Driggs | 45-4551946 | 1 | $178K | $212K | 2023-09-30 |
| [St. Marys Health](https://troveproject.com/hospitals/#h=820226453) | Cottonwood | 82-0226453 | 1 | $73K | $49K | 2022-12-31 |
| [Caribou Memorial Hospital](https://troveproject.com/hospitals/#h=863190906) | Soda Springs | 86-3190906 | 1 | $56K | $75K | 2022-12-31 |
| [Clearwater Valley Health](https://troveproject.com/hospitals/#h=820497771) | Orofino | 82-0497771 | 1 | $66K | $50K | 2022-12-31 |

## Query Idaho hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'ID' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/idaho/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
