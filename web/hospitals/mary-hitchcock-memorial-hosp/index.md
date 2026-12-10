# Mary Hitchcock Memorial Hosp charity care (Lebanon, New Hampshire, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Mary Hitchcock Memorial Hosp in Lebanon, NH reported $7.4M ($7,449,779) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $14.0M ($14,042,732) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $6.6M larger than the IRS Schedule H figure (47% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,100,618 for uninsured patients (column 1) and $7,942,114 for insured patients (column 2).

The cost report also shows $493,708 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Mary Hitchcock Memorial Hosp
- Location: Lebanon, New Hampshire
- EIN (IRS): 02-0222140
- CCN (CMS): 300003
- Ranked index position: #80 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,449,779
- IRS 990 Sch. H line 7a (c) gross: $7,449,779
- IRS 990 Sch. H line 7b Medicaid (net): $159,516,083
- IRS 990 total community benefit: $237,678,870 (12.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $14,042,732
- CMS S-10 line 23 col 1 (uninsured): $6,100,618
- CMS S-10 line 23 col 2 (insured): $7,942,114
- CMS S-10 line 5 (DSH / provider tax): $493,708
- CMS S-10 line 30 (uncompensated care): $22,298,876
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$6,592,953 (47% of larger)
- Total expenses (IRS 990): $1,923,168,492
- Total operating expenses (CMS G-3): $1,909,498,436
- Home-county CDC SVI (2022): 26th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/20222140/202421349349304777/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=300003)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=20222140)

## Other ranked hospitals in New Hampshire

- [Elliot Hospital](https://troveproject.com/hospitals/elliot-hospital/index.md) (Manchester): IRS $9.3M, CMS $16.5M
- [Concord Hospital  Inc.](https://troveproject.com/hospitals/concord-hospital-inc/index.md) (Concord): IRS $2.0M, CMS $7.3M
- [Southern Nh Medical Center](https://troveproject.com/hospitals/southern-nh-medical-center/index.md) (Nashua): IRS $1.6M, CMS $6.0M
- [Cheshire Medical Center](https://troveproject.com/hospitals/cheshire-medical-center/index.md) (Keene): IRS $2.3M, CMS $4.2M
- [Valley Regional Hospital](https://troveproject.com/hospitals/valley-regional-hospital/index.md) (Claremont): IRS $1.9M, CMS $1.2M
- [Catholic Medical Center](https://troveproject.com/hospitals/catholic-medical-center/index.md) (Manchester): IRS $5.8M, CMS $6.2M
- [St. Joseph Hospital](https://troveproject.com/hospitals/st-joseph-hospital-nh/index.md) (Nashua): IRS $1.4M, CMS $1.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '020222140';
```

Page: https://troveproject.com/hospitals/mary-hitchcock-memorial-hosp/ (updated 2026-12-10). All New Hampshire hospitals: https://troveproject.com/hospitals/new-hampshire/. Not medical, legal, or financial advice.
