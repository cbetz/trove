# Deaconess Hospital charity care (Evansville, Indiana, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Deaconess Hospital in Evansville, IN reported $14.1M ($14,101,233) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $18.3M ($18,319,084) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.2M larger than the IRS Schedule H figure (23% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $10,145,761 for uninsured patients (column 1) and $8,173,323 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Deaconess Hospital
- Location: Evansville, Indiana
- EIN (IRS): 35-0593390
- CCN (CMS): 150082
- Ranked index position: #126 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $14,101,233
- IRS 990 Sch. H line 7a (c) gross: $14,101,233
- IRS 990 Sch. H line 7b Medicaid (net): $47,904,366
- IRS 990 total community benefit: $71,486,641 (6.1% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $18,319,084
- CMS S-10 line 23 col 1 (uninsured): $10,145,761
- CMS S-10 line 23 col 2 (insured): $8,173,323
- CMS S-10 line 30 (uncompensated care): $21,994,212
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$4,217,851 (23% of larger)
- Total expenses (IRS 990): $1,170,972,517
- Total operating expenses (CMS G-3): $1,169,544,790
- Home-county CDC SVI (2022): 56th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/350593390/202422289349303707/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=150082)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=350593390)

## Other ranked hospitals in Indiana

- [Parkview Hospital](https://troveproject.com/hospitals/parkview-hospital/index.md) (Fort Wayne): IRS $13.8M, CMS $23.8M
- [Ascension St. Vincent Hospital](https://troveproject.com/hospitals/ascension-st-vincent-hospital/index.md) (Indianapolis): IRS $17.8M, CMS $22.8M
- [Memorial Hospital Of South Bend  Inc](https://troveproject.com/hospitals/memorial-hospital-of-south-bend-inc/index.md) (South Bend): IRS $1.3M, CMS $4.2M
- [Ascension St. Vincent Evansville](https://troveproject.com/hospitals/ascension-st-vincent-evansville/index.md) (Evansville): IRS $5.5M, CMS $8.1M
- [Ball Memorial Hospital](https://troveproject.com/hospitals/ball-memorial-hospital/index.md) (Muncie): IRS $5.8M, CMS $7.4M
- [Ascension St. Vincent Anderson](https://troveproject.com/hospitals/ascension-st-vincent-anderson/index.md) (Anderson): IRS $2.8M, CMS $4.0M
- [Ascension St. Vincent Carmel](https://troveproject.com/hospitals/ascension-st-vincent-carmel/index.md) (Carmel): IRS $1.3M, CMS $2.4M
- [Marion General Hospital](https://troveproject.com/hospitals/marion-general-hospital/index.md) (Marion): IRS $3.5M, CMS $4.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '350593390';
```

Page: https://troveproject.com/hospitals/deaconess-hospital/ (updated 2026-12-10). All Indiana hospitals: https://troveproject.com/hospitals/indiana/. Not medical, legal, or financial advice.
