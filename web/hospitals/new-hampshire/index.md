# New Hampshire nonprofit hospital charity care (TY2022)

trove matches 22 nonprofit hospital systems in New Hampshire across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 21 have both figures reported, and 8 meet the single-facility, same-period criteria for the ranked index.

Among the 8 ranked single-facility hospitals in New Hampshire, 1 list direct offsetting revenue in IRS line 7a column (d) and 7 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in New Hampshire (8)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 68 | [Elliot Hospital](https://troveproject.com/hospitals/elliot-hospital/index.md) | Manchester | $9.3M | $16.5M | +$7.2M | 44% |
| 80 | [Mary Hitchcock Memorial Hosp](https://troveproject.com/hospitals/mary-hitchcock-memorial-hosp/index.md) | Lebanon | $7.4M | $14.0M | +$6.6M | 47% |
| 96 | [Concord Hospital  Inc.](https://troveproject.com/hospitals/concord-hospital-inc/index.md) | Concord | $2.0M | $7.3M | +$5.3M | 73% |
| 120 | [Southern Nh Medical Center](https://troveproject.com/hospitals/southern-nh-medical-center/index.md) | Nashua | $1.6M | $6.0M | +$4.4M | 73% |
| 218 | [Cheshire Medical Center](https://troveproject.com/hospitals/cheshire-medical-center/index.md) | Keene | $2.3M | $4.2M | +$1.9M | 45% |
| 351 | [Valley Regional Hospital](https://troveproject.com/hospitals/valley-regional-hospital/index.md) | Claremont | $1.9M | $1.2M | −$676K | 36% |
| 405 | [Catholic Medical Center](https://troveproject.com/hospitals/catholic-medical-center/index.md) | Manchester | $5.8M | $6.2M | +$365K | 6% |
| 461 | [St. Joseph Hospital](https://troveproject.com/hospitals/st-joseph-hospital-nh/index.md) | Nashua | $1.4M | $1.3M | −$108K | 8% |

## Other matched nonprofit hospital systems in New Hampshire (14)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Exeter Hospital Inc.](https://troveproject.com/hospitals/#h=222674014) | Exeter | 22-2674014 | 1 | $588K | $2.5M | 2023-09-30 |
| [Concord Hospital - Laconia](https://troveproject.com/hospitals/#h=851443782) | Laconia | 85-1443782 | 1 | $1.1M | $472K | 2023-09-30 |
| [Littleton Regional Healthcare](https://troveproject.com/hospitals/#h=20222152) | Littleton | 02-0222152 | 1 | $475K | $735K | 2023-09-30 |
| [Monadnock Community Hospital](https://troveproject.com/hospitals/#h=20222157) | Peterborough | 02-0222157 | 1 | $267K | $2.5M | 2023-09-30 |
| [Memorial Hospital](https://troveproject.com/hospitals/#h=20222156) | North Conway | 02-0222156 | 1 | $664K | $1.2M | 2023-09-30 |
| [Huggins Hospital](https://troveproject.com/hospitals/#h=20223332) | Wolfeboro | 02-0223332 | 1 | $242K | $645K | 2023-09-30 |
| [Alice Peck Day Memorial Hospital](https://troveproject.com/hospitals/#h=20222791) | Lebanon | 02-0222791 | 1 | $907K | not reported | 2023-06-30 |
| [Weeks Medical Center](https://troveproject.com/hospitals/#h=20222242) | Lancaster | 02-0222242 | 1 | $191K | $277K | 2023-09-30 |
| [Androscoggin Valley Hospital](https://troveproject.com/hospitals/#h=20280367) | Berlin | 02-0280367 | 1 | $426K | $566K | 2023-09-30 |
| [New London Hospital](https://troveproject.com/hospitals/#h=20222171) | New London | 02-0222171 | 1 | $696K | $1.8M | 2023-06-30 |
| [Speare Memorial Hospital](https://troveproject.com/hospitals/#h=20226774) | Plymouth | 02-0226774 | 1 | $265K | $234K | 2023-06-30 |
| [Cottage Hospital](https://troveproject.com/hospitals/#h=20223321) | Woodsville | 02-0223321 | 1 | $88K | $1.0M | 2023-09-30 |
| [Upper Connecticut Valley Hospital](https://troveproject.com/hospitals/#h=20276210) | Colebrook | 02-0276210 | 1 | $202K | $278K | 2023-09-30 |
| [Concord Hospital - Franklin](https://troveproject.com/hospitals/#h=851433123) | Franklin | 85-1433123 | 1 | $405K | $312K | 2023-09-30 |

## Query New Hampshire hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'NH' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/new-hampshire/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
