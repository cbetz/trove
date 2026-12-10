# St Bernards Medical Center charity care (Jonesboro, Arkansas, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), St Bernards Medical Center in Jonesboro, AR reported $10.0M ($9,959,424) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $15.8M ($15,794,948) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $5.8M larger than the IRS Schedule H figure (37% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,873,077 for uninsured patients (column 1) and $8,921,871 for insured patients (column 2).

The cost report also shows $22,424,830 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St Bernards Medical Center
- Location: Jonesboro, Arkansas
- EIN (IRS): 71-0290019
- CCN (CMS): 040020
- Ranked index position: #88 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $9,959,424
- IRS 990 Sch. H line 7a (c) gross: $9,959,424
- IRS 990 total community benefit: $16,387,979 (3.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $15,794,948
- CMS S-10 line 23 col 1 (uninsured): $6,873,077
- CMS S-10 line 23 col 2 (insured): $8,921,871
- CMS S-10 line 5 (DSH / provider tax): $22,424,830
- CMS S-10 line 30 (uncompensated care): $23,275,073
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$5,835,524 (37% of larger)
- Total expenses (IRS 990): $538,779,531
- Total operating expenses (CMS G-3): $538,662,897
- Home-county CDC SVI (2022): 83rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/710290019/202432279349302353/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=040020)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=710290019)

## Other ranked hospitals in Arkansas

- [Bhmc-Conway](https://troveproject.com/hospitals/bhmc-conway/index.md) (Conway): IRS $1.5M, CMS $3.7M
- [Nea Baptist Memorial Hospital](https://troveproject.com/hospitals/nea-baptist-memorial-hospital/index.md) (Jonesboro): IRS $6.5M, CMS $4.8M
- [Jefferson Regional Medical Center](https://troveproject.com/hospitals/jefferson-regional-medical-center/index.md) (Pine Bluff): IRS $2.7M, CMS $1.3M
- [Baxter Regional Medical Center](https://troveproject.com/hospitals/baxter-regional-medical-center/index.md) (Mountain Home): IRS $1.8M, CMS $1.1M
- [Washington Regional Medical Center](https://troveproject.com/hospitals/washington-regional-medical-center/index.md) (Fayetteville): IRS $8.6M, CMS $8.1M
- [Bmh-Crittenden](https://troveproject.com/hospitals/bmh-crittenden/index.md) (West Memphis): IRS $2.1M, CMS $1.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '710290019';
```

Page: https://troveproject.com/hospitals/st-bernards-medical-center/ (updated 2026-12-10). All Arkansas hospitals: https://troveproject.com/hospitals/arkansas/. Not medical, legal, or financial advice.
