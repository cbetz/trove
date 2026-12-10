# Jefferson Regional Medical Center charity care (Pine Bluff, Arkansas, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Jefferson Regional Medical Center in Pine Bluff, AR reported $2.7M ($2,689,034) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.3M ($1,266,633) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.4M larger than the CMS Worksheet S-10 figure (53% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $285,644 for uninsured patients (column 1) and $980,989 for insured patients (column 2).

The cost report also shows $12,051,287 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Jefferson Regional Medical Center
- Location: Pine Bluff, Arkansas
- EIN (IRS): 71-0329353
- CCN (CMS): 040071
- Ranked index position: #263 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,689,034
- IRS 990 Sch. H line 7a (c) gross: $2,689,034
- IRS 990 Sch. H line 7b Medicaid (net): $4,272,906
- IRS 990 total community benefit: $23,056,898 (9.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,266,633
- CMS S-10 line 23 col 1 (uninsured): $285,644
- CMS S-10 line 23 col 2 (insured): $980,989
- CMS S-10 line 5 (DSH / provider tax): $12,051,287
- CMS S-10 line 30 (uncompensated care): $4,435,247
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$1,422,401 (53% of larger)
- Total expenses (IRS 990): $244,028,278
- Total operating expenses (CMS G-3): $241,657,342
- Home-county CDC SVI (2022): 91st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/710329353/202441319349303819/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=040071)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=710329353)

## Other ranked hospitals in Arkansas

- [St Bernards Medical Center](https://troveproject.com/hospitals/st-bernards-medical-center/index.md) (Jonesboro): IRS $10.0M, CMS $15.8M
- [Bhmc-Conway](https://troveproject.com/hospitals/bhmc-conway/index.md) (Conway): IRS $1.5M, CMS $3.7M
- [Nea Baptist Memorial Hospital](https://troveproject.com/hospitals/nea-baptist-memorial-hospital/index.md) (Jonesboro): IRS $6.5M, CMS $4.8M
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
WHERE ein = '710329353';
```

Page: https://troveproject.com/hospitals/jefferson-regional-medical-center/ (updated 2026-12-10). All Arkansas hospitals: https://troveproject.com/hospitals/arkansas/. Not medical, legal, or financial advice.
