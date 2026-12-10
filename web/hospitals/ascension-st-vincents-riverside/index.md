# Ascension St. Vincents Riverside charity care (Jacksonville, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Ascension St. Vincents Riverside in Jacksonville, FL reported $7.2M ($7,243,171) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $14.0M ($13,992,183) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $6.7M larger than the IRS Schedule H figure (48% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $11,581,452 for uninsured patients (column 1) and $2,410,731 for insured patients (column 2).

The cost report also shows $8,045,814 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ascension St. Vincents Riverside
- Location: Jacksonville, Florida
- EIN (IRS): 59-0624449
- CCN (CMS): 100040
- Ranked index position: #77 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,243,171
- IRS 990 Sch. H line 7a (c) gross: $7,243,171
- IRS 990 Sch. H line 7b Medicaid (net): $18,452,002
- IRS 990 total community benefit: $34,629,294 (7.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $13,992,183
- CMS S-10 line 23 col 1 (uninsured): $11,581,452
- CMS S-10 line 23 col 2 (insured): $2,410,731
- CMS S-10 line 5 (DSH / provider tax): $8,045,814
- CMS S-10 line 30 (uncompensated care): $19,694,023
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$6,749,012 (48% of larger)
- Total expenses (IRS 990): $471,072,320
- Total operating expenses (CMS G-3): $472,046,774
- Home-county CDC SVI (2022): 79th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/590624449/202441359349308594/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=100040)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=590624449)

## Other ranked hospitals in Florida

- [Tampa General Hospital](https://troveproject.com/hospitals/tampa-general-hospital/index.md) (Tampa): IRS $51.0M, CMS $102.2M
- [St. Josephs Hospital](https://troveproject.com/hospitals/st-josephs-hospital/index.md) (Tampa): IRS $24.3M, CMS $56.8M
- [Baptist Medical Center](https://troveproject.com/hospitals/baptist-medical-center/index.md) (Jacksonville): IRS $34.8M, CMS $52.6M
- [Bayfront Health St. Petersburg](https://troveproject.com/hospitals/bayfront-health-st-petersburg/index.md) (St Petersburg): IRS $4.4M, CMS $17.6M
- [St. Anthonys Hospital](https://troveproject.com/hospitals/st-anthonys-hospital/index.md) (St Petersburg): IRS $10.9M, CMS $22.1M
- [Boca Raton Regional Hospital](https://troveproject.com/hospitals/boca-raton-regional-hospital/index.md) (Boca Raton): IRS $14.4M, CMS $4.3M
- [Winter Haven Hospital](https://troveproject.com/hospitals/winter-haven-hospital/index.md) (Winter Haven): IRS $10.8M, CMS $17.7M
- [Ascension St. Vincents Southside Ho](https://troveproject.com/hospitals/ascension-st-vincents-southside-ho/index.md) (Jacksonville): IRS $5.5M, CMS $11.1M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '590624449';
```

Page: https://troveproject.com/hospitals/ascension-st-vincents-riverside/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
