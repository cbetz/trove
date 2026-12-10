# Ascension St. Vincents Southside Ho charity care (Jacksonville, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Ascension St. Vincents Southside Ho in Jacksonville, FL reported $5.5M ($5,547,385) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $11.1M ($11,079,070) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $5.5M larger than the IRS Schedule H figure (50% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $9,277,557 for uninsured patients (column 1) and $1,801,513 for insured patients (column 2).

The cost report also shows $4,585,822 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ascension St. Vincents Southside Ho
- Location: Jacksonville, Florida
- EIN (IRS): 26-0479484
- CCN (CMS): 100307
- Ranked index position: #90 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,547,385
- IRS 990 Sch. H line 7a (c) gross: $5,547,385
- IRS 990 Sch. H line 7b Medicaid (net): $14,661,197
- IRS 990 total community benefit: $20,454,062 (8.3% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $11,079,070
- CMS S-10 line 23 col 1 (uninsured): $9,277,557
- CMS S-10 line 23 col 2 (insured): $1,801,513
- CMS S-10 line 5 (DSH / provider tax): $4,585,822
- CMS S-10 line 30 (uncompensated care): $15,200,766
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$5,531,685 (50% of larger)
- Total expenses (IRS 990): $245,278,689
- Total operating expenses (CMS G-3): $240,901,914
- Home-county CDC SVI (2022): 79th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/260479484/202411319349305331/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=100307)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=260479484)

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
WHERE ein = '260479484';
```

Page: https://troveproject.com/hospitals/ascension-st-vincents-southside-ho/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
