# Bmh-Crittenden charity care (West Memphis, Arkansas, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Bmh-Crittenden in West Memphis, AR reported $2.1M ($2,063,039) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.9M ($1,884,393) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $179K larger than the CMS Worksheet S-10 figure (9% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,883,519 for uninsured patients (column 1) and $874 for insured patients (column 2).

The cost report also shows $1,816,553 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Bmh-Crittenden
- Location: West Memphis, Arkansas
- EIN (IRS): 82-3844150
- CCN (CMS): 040156
- Ranked index position: #453 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,063,039
- IRS 990 Sch. H line 7a (c) gross: $2,063,039
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $762,816
- IRS 990 total community benefit: $3,124,115 (14.1% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,884,393
- CMS S-10 line 23 col 1 (uninsured): $1,883,519
- CMS S-10 line 23 col 2 (insured): $874
- CMS S-10 line 5 (DSH / provider tax): $1,816,553
- CMS S-10 line 30 (uncompensated care): $2,325,073
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$178,646 (9% of larger)
- Total expenses (IRS 990): $22,174,382
- Total operating expenses (CMS G-3): $22,174,320
- Home-county CDC SVI (2022): 92nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/823844150/202442279349303869/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=040156)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=823844150)

## Other ranked hospitals in Arkansas

- [St Bernards Medical Center](https://troveproject.com/hospitals/st-bernards-medical-center/index.md) (Jonesboro): IRS $10.0M, CMS $15.8M
- [Bhmc-Conway](https://troveproject.com/hospitals/bhmc-conway/index.md) (Conway): IRS $1.5M, CMS $3.7M
- [Nea Baptist Memorial Hospital](https://troveproject.com/hospitals/nea-baptist-memorial-hospital/index.md) (Jonesboro): IRS $6.5M, CMS $4.8M
- [Jefferson Regional Medical Center](https://troveproject.com/hospitals/jefferson-regional-medical-center/index.md) (Pine Bluff): IRS $2.7M, CMS $1.3M
- [Baxter Regional Medical Center](https://troveproject.com/hospitals/baxter-regional-medical-center/index.md) (Mountain Home): IRS $1.8M, CMS $1.1M
- [Washington Regional Medical Center](https://troveproject.com/hospitals/washington-regional-medical-center/index.md) (Fayetteville): IRS $8.6M, CMS $8.1M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '823844150';
```

Page: https://troveproject.com/hospitals/bmh-crittenden/ (updated 2026-12-10). All Arkansas hospitals: https://troveproject.com/hospitals/arkansas/. Not medical, legal, or financial advice.
