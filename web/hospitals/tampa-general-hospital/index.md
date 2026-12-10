# Tampa General Hospital charity care (Tampa, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Tampa General Hospital in Tampa, FL reported $51.0M ($51,039,498) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $102.2M ($102,196,254) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $51.2M larger than the IRS Schedule H figure (50% of the larger figure).

On IRS Schedule H line 7a, Tampa General Hospital reported $91,039,498 in gross expense (column c) minus $40,000,000 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $91,581,219 for uninsured patients (column 1) and $10,615,035 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Tampa General Hospital
- Location: Tampa, Florida
- EIN (IRS): 59-3458145
- CCN (CMS): 100128
- Ranked index position: #2 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $51,039,498
- IRS 990 Sch. H line 7a (c) gross: $91,039,498
- IRS 990 Sch. H line 7a (d) offset: $40,000,000
- IRS 990 Sch. H line 7b Medicaid (net): $184,133,902
- IRS 990 total community benefit: $301,831,677 (13.9% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $102,196,254
- CMS S-10 line 23 col 1 (uninsured): $91,581,219
- CMS S-10 line 23 col 2 (insured): $10,615,035
- CMS S-10 line 30 (uncompensated care): $102,819,869
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$51,156,756 (50% of larger)
- Total expenses (IRS 990): $2,174,424,743
- Total operating expenses (CMS G-3): $2,146,142,409
- Home-county CDC SVI (2022): 78th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/593458145/202442279349300629/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=100128)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=593458145)

## Other ranked hospitals in Florida

- [St. Josephs Hospital](https://troveproject.com/hospitals/st-josephs-hospital/index.md) (Tampa): IRS $24.3M, CMS $56.8M
- [Baptist Medical Center](https://troveproject.com/hospitals/baptist-medical-center/index.md) (Jacksonville): IRS $34.8M, CMS $52.6M
- [Bayfront Health St. Petersburg](https://troveproject.com/hospitals/bayfront-health-st-petersburg/index.md) (St Petersburg): IRS $4.4M, CMS $17.6M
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
WHERE ein = '593458145';
```

Page: https://troveproject.com/hospitals/tampa-general-hospital/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
