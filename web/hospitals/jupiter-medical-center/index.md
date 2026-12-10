# Jupiter Medical Center charity care (Jupiter, Florida, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Jupiter Medical Center in Jupiter, FL reported $6.4M ($6,414,626) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.1M ($3,137,238) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $3.3M larger than the CMS Worksheet S-10 figure (51% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,443,912 for uninsured patients (column 1) and $693,326 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Jupiter Medical Center
- Location: Jupiter, Florida
- EIN (IRS): 59-1460239
- CCN (CMS): 100253
- Ranked index position: #149 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,414,626
- IRS 990 Sch. H line 7a (c) gross: $6,414,626
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $15,926,771
- IRS 990 total community benefit: $34,859,003 (8.2% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $3,137,238
- CMS S-10 line 23 col 1 (uninsured): $2,443,912
- CMS S-10 line 23 col 2 (insured): $693,326
- CMS S-10 line 30 (uncompensated care): $5,414,913
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$3,277,388 (51% of larger)
- Total expenses (IRS 990): $422,851,968
- Total operating expenses (CMS G-3): $409,546,780
- Home-county CDC SVI (2022): 80th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/591460239/202412289349303326/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=100253)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=591460239)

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
WHERE ein = '591460239';
```

Page: https://troveproject.com/hospitals/jupiter-medical-center/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
