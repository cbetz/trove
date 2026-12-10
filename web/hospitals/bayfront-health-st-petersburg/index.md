# Bayfront Health St. Petersburg charity care (St Petersburg, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Bayfront Health St. Petersburg in St Petersburg, FL reported $4.4M ($4,351,102) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $17.6M ($17,558,544) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $13.2M larger than the IRS Schedule H figure (75% of the larger figure).

On IRS Schedule H line 7a, Bayfront Health St. Petersburg reported $14,298,424 in gross expense (column c) minus $9,947,322 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $12,992,062 for uninsured patients (column 1) and $4,566,482 for insured patients (column 2).

The cost report also shows $26,880,140 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Bayfront Health St. Petersburg
- Location: St Petersburg, Florida
- EIN (IRS): 84-5074208
- CCN (CMS): 100032
- Ranked index position: #25 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,351,102
- IRS 990 Sch. H line 7a (c) gross: $14,298,424
- IRS 990 Sch. H line 7a (d) offset: $9,947,322
- IRS 990 Sch. H line 7b Medicaid (net): $35,234,258
- IRS 990 total community benefit: $48,883,365 (14.3% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $17,558,544
- CMS S-10 line 23 col 1 (uninsured): $12,992,062
- CMS S-10 line 23 col 2 (insured): $4,566,482
- CMS S-10 line 5 (DSH / provider tax): $26,880,140
- CMS S-10 line 30 (uncompensated care): $19,863,373
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$13,207,442 (75% of larger)
- Total expenses (IRS 990): $342,974,365
- Total operating expenses (CMS G-3): $341,803,349
- Home-county CDC SVI (2022): 71st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/845074208/202442279349300739/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=100032)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=845074208)

## Other ranked hospitals in Florida

- [Tampa General Hospital](https://troveproject.com/hospitals/tampa-general-hospital/index.md) (Tampa): IRS $51.0M, CMS $102.2M
- [St. Josephs Hospital](https://troveproject.com/hospitals/st-josephs-hospital/index.md) (Tampa): IRS $24.3M, CMS $56.8M
- [Baptist Medical Center](https://troveproject.com/hospitals/baptist-medical-center/index.md) (Jacksonville): IRS $34.8M, CMS $52.6M
- [St. Anthonys Hospital](https://troveproject.com/hospitals/st-anthonys-hospital/index.md) (St Petersburg): IRS $10.9M, CMS $22.1M
- [Boca Raton Regional Hospital](https://troveproject.com/hospitals/boca-raton-regional-hospital/index.md) (Boca Raton): IRS $14.4M, CMS $4.3M
- [Winter Haven Hospital](https://troveproject.com/hospitals/winter-haven-hospital/index.md) (Winter Haven): IRS $10.8M, CMS $17.7M
- [Ascension St. Vincents Riverside](https://troveproject.com/hospitals/ascension-st-vincents-riverside/index.md) (Jacksonville): IRS $7.2M, CMS $14.0M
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
WHERE ein = '845074208';
```

Page: https://troveproject.com/hospitals/bayfront-health-st-petersburg/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
