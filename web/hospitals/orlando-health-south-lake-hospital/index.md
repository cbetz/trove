# Orlando Health South Lake Hospital charity care (Clermont, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Orlando Health South Lake Hospital in Clermont, FL reported $12.9M ($12,884,429) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $17.1M ($17,140,897) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.3M larger than the IRS Schedule H figure (25% of the larger figure).

On IRS Schedule H line 7a, Orlando Health South Lake Hospital reported $13,862,921 in gross expense (column c) minus $978,492 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $10,756,326 for uninsured patients (column 1) and $6,384,571 for insured patients (column 2).

The cost report also shows $6,035,983 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Orlando Health South Lake Hospital
- Location: Clermont, Florida
- EIN (IRS): 59-3322533
- CCN (CMS): 100051
- Ranked index position: #125 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $12,884,429
- IRS 990 Sch. H line 7a (c) gross: $13,862,921
- IRS 990 Sch. H line 7a (d) offset: $978,492
- IRS 990 Sch. H line 7b Medicaid (net): $30,098,602
- IRS 990 total community benefit: $46,187,629 (13.8% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $17,140,897
- CMS S-10 line 23 col 1 (uninsured): $10,756,326
- CMS S-10 line 23 col 2 (insured): $6,384,571
- CMS S-10 line 5 (DSH / provider tax): $6,035,983
- CMS S-10 line 30 (uncompensated care): $18,876,863
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$4,256,468 (25% of larger)
- Total expenses (IRS 990): $335,040,644
- Total operating expenses (CMS G-3): $336,224,499
- Home-county CDC SVI (2022): 62nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/593322533/202422279349303602/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=100051)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=593322533)

## Other ranked hospitals in Florida

- [Tampa General Hospital](https://troveproject.com/hospitals/tampa-general-hospital/index.md) (Tampa): IRS $51.0M, CMS $102.2M
- [St. Josephs Hospital](https://troveproject.com/hospitals/st-josephs-hospital/index.md) (Tampa): IRS $24.3M, CMS $56.8M
- [Baptist Medical Center](https://troveproject.com/hospitals/baptist-medical-center/index.md) (Jacksonville): IRS $34.8M, CMS $52.6M
- [Bayfront Health St. Petersburg](https://troveproject.com/hospitals/bayfront-health-st-petersburg/index.md) (St Petersburg): IRS $4.4M, CMS $17.6M
- [St. Anthonys Hospital](https://troveproject.com/hospitals/st-anthonys-hospital/index.md) (St Petersburg): IRS $10.9M, CMS $22.1M
- [Boca Raton Regional Hospital](https://troveproject.com/hospitals/boca-raton-regional-hospital/index.md) (Boca Raton): IRS $14.4M, CMS $4.3M
- [Winter Haven Hospital](https://troveproject.com/hospitals/winter-haven-hospital/index.md) (Winter Haven): IRS $10.8M, CMS $17.7M
- [Ascension St. Vincents Riverside](https://troveproject.com/hospitals/ascension-st-vincents-riverside/index.md) (Jacksonville): IRS $7.2M, CMS $14.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '593322533';
```

Page: https://troveproject.com/hospitals/orlando-health-south-lake-hospital/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
