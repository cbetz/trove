# Marion Regional Medical Center charity care (Hamilton, Alabama, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Marion Regional Medical Center in Hamilton, AL reported $1.1M ($1,082,374) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.3M ($1,292,789) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $210K larger than the IRS Schedule H figure (16% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,275,240 for uninsured patients (column 1) and $17,549 for insured patients (column 2).

The cost report also shows $1,228,108 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Marion Regional Medical Center
- Location: Hamilton, Alabama
- EIN (IRS): 64-0926753
- CCN (CMS): 010044
- Ranked index position: #440 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,082,374
- IRS 990 Sch. H line 7a (c) gross: $1,082,374
- IRS 990 total community benefit: $1,082,374 (4.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,292,789
- CMS S-10 line 23 col 1 (uninsured): $1,275,240
- CMS S-10 line 23 col 2 (insured): $17,549
- CMS S-10 line 5 (DSH / provider tax): $1,228,108
- CMS S-10 line 30 (uncompensated care): $2,146,496
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$210,415 (16% of larger)
- Total expenses (IRS 990): $23,302,301
- Total operating expenses (CMS G-3): $23,133,477
- Home-county CDC SVI (2022): 69th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/640926753/202432289349302163/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=010044)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=640926753)

## Other ranked hospitals in Alabama

- [St Vincents Birmingham](https://troveproject.com/hospitals/st-vincents-birmingham/index.md) (Birmingham): IRS $1.9M, CMS $14.1M
- [St. Vincents East](https://troveproject.com/hospitals/st-vincents-east/index.md) (Birmingham): IRS $9.0M, CMS $17.8M
- [Providence Hospital](https://troveproject.com/hospitals/providence-hospital/index.md) (Mobile): IRS $5.7M, CMS $13.6M
- [Russell Medical Center](https://troveproject.com/hospitals/russell-medical-center/index.md) (Alexander City): IRS $3.0M, CMS $2.2M
- [Cullman Regional](https://troveproject.com/hospitals/cullman-regional/index.md) (Cullman): IRS $1.9M, CMS $2.3M
- [Jackson Hospital And Clinic  Inc](https://troveproject.com/hospitals/jackson-hospital-and-clinic-inc/index.md) (Montgomery): IRS $8.8M, CMS $8.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '640926753';
```

Page: https://troveproject.com/hospitals/marion-regional-medical-center/ (updated 2026-12-10). All Alabama hospitals: https://troveproject.com/hospitals/alabama/. Not medical, legal, or financial advice.
