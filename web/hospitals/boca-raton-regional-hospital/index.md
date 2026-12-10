# Boca Raton Regional Hospital charity care (Boca Raton, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Boca Raton Regional Hospital in Boca Raton, FL reported $14.4M ($14,427,728) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.3M ($4,311,994) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $10.1M larger than the CMS Worksheet S-10 figure (70% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,172,458 for uninsured patients (column 1) and $2,139,536 for insured patients (column 2).

The cost report also shows $958,588 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Boca Raton Regional Hospital
- Location: Boca Raton, Florida
- EIN (IRS): 59-1006663
- CCN (CMS): 100168
- Ranked index position: #38 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $14,427,728
- IRS 990 Sch. H line 7a (c) gross: $14,427,728
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $18,335,297 (2.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $4,311,994
- CMS S-10 line 23 col 1 (uninsured): $2,172,458
- CMS S-10 line 23 col 2 (insured): $2,139,536
- CMS S-10 line 5 (DSH / provider tax): $958,588
- CMS S-10 line 30 (uncompensated care): $5,607,984
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$10,115,734 (70% of larger)
- Total expenses (IRS 990): $708,112,381
- Total operating expenses (CMS G-3): $690,187,786
- Home-county CDC SVI (2022): 80th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/591006663/202432269349300723/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=100168)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=591006663)

## Other ranked hospitals in Florida

- [Tampa General Hospital](https://troveproject.com/hospitals/tampa-general-hospital/index.md) (Tampa): IRS $51.0M, CMS $102.2M
- [St. Josephs Hospital](https://troveproject.com/hospitals/st-josephs-hospital/index.md) (Tampa): IRS $24.3M, CMS $56.8M
- [Baptist Medical Center](https://troveproject.com/hospitals/baptist-medical-center/index.md) (Jacksonville): IRS $34.8M, CMS $52.6M
- [Bayfront Health St. Petersburg](https://troveproject.com/hospitals/bayfront-health-st-petersburg/index.md) (St Petersburg): IRS $4.4M, CMS $17.6M
- [St. Anthonys Hospital](https://troveproject.com/hospitals/st-anthonys-hospital/index.md) (St Petersburg): IRS $10.9M, CMS $22.1M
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
WHERE ein = '591006663';
```

Page: https://troveproject.com/hospitals/boca-raton-regional-hospital/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
