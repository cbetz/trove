# Lenox Hill Hospital charity care (New York, New York, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Lenox Hill Hospital in New York, NY reported $40.7M ($40,676,692) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $22.0M ($22,018,557) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $18.7M larger than the CMS Worksheet S-10 figure (46% of the larger figure).

On IRS Schedule H line 7a, Lenox Hill Hospital reported $45,172,040 in gross expense (column c) minus $4,495,348 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $11,658,224 for uninsured patients (column 1) and $10,360,333 for insured patients (column 2).

The cost report also shows $10,961,510 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Lenox Hill Hospital
- Location: New York, New York
- EIN (IRS): 13-1624070
- CCN (CMS): 330119
- Ranked index position: #14 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $40,676,692
- IRS 990 Sch. H line 7a (c) gross: $45,172,040
- IRS 990 Sch. H line 7a (d) offset: $4,495,348
- IRS 990 Sch. H line 7b Medicaid (net): $82,961,974
- IRS 990 total community benefit: $255,362,521 (14.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $22,018,557
- CMS S-10 line 23 col 1 (uninsured): $11,658,224
- CMS S-10 line 23 col 2 (insured): $10,360,333
- CMS S-10 line 5 (DSH / provider tax): $10,961,510
- CMS S-10 line 30 (uncompensated care): $24,234,657
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): −$18,658,135 (46% of larger)
- Total expenses (IRS 990): $1,750,530,561
- Total operating expenses (CMS G-3): $1,784,547,946
- Home-county CDC SVI (2022): 73rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/131624070/202313179349302341/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=330119)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=131624070)

## Other ranked hospitals in New York

- [Long Island Jewish Medical Center](https://troveproject.com/hospitals/long-island-jewish-medical-center/index.md) (New Hyde Park): IRS $73.0M, CMS $36.9M
- [North Shore University Hospital](https://troveproject.com/hospitals/north-shore-university-hospital/index.md) (Manhasset): IRS $58.9M, CMS $26.9M
- [Maimonides Medical Center](https://troveproject.com/hospitals/maimonides-medical-center/index.md) (Brooklyn): IRS $45.9M, CMS $20.1M
- [Montefiore Medical Center](https://troveproject.com/hospitals/montefiore-medical-center/index.md) (Bronx): IRS $38.9M, CMS $24.0M
- [Nyu Langone Hospitals](https://troveproject.com/hospitals/nyu-langone-hospitals/index.md) (New York): IRS $77.0M, CMS $89.3M
- [South Shore University Hospital](https://troveproject.com/hospitals/south-shore-university-hospital/index.md) (Bay Shore): IRS $23.6M, CMS $13.7M
- [Sbh Health System](https://troveproject.com/hospitals/sbh-health-system/index.md) (Bronx): IRS $3.5M, CMS $12.4M
- [Hospital For Special Surgery](https://troveproject.com/hospitals/hospital-for-special-surgery/index.md) (New York): IRS $16.1M, CMS $7.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '131624070';
```

Page: https://troveproject.com/hospitals/lenox-hill-hospital/ (updated 2026-12-10). All New York hospitals: https://troveproject.com/hospitals/new-york/. Not medical, legal, or financial advice.
