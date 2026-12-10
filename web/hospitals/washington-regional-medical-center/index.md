# Washington Regional Medical Center charity care (Fayetteville, Arkansas, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Washington Regional Medical Center in Fayetteville, AR reported $8.6M ($8,629,422) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $8.1M ($8,124,681) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $505K larger than the CMS Worksheet S-10 figure (6% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,476,680 for uninsured patients (column 1) and $1,648,001 for insured patients (column 2).

The cost report also shows $11,257,316 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Washington Regional Medical Center
- Location: Fayetteville, Arkansas
- EIN (IRS): 71-0664687
- CCN (CMS): 040004
- Ranked index position: #379 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,629,422
- IRS 990 Sch. H line 7a (c) gross: $8,629,422
- IRS 990 Sch. H line 7b Medicaid (net): $5,981,042
- IRS 990 total community benefit: $25,130,267 (6.9% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $8,124,681
- CMS S-10 line 23 col 1 (uninsured): $6,476,680
- CMS S-10 line 23 col 2 (insured): $1,648,001
- CMS S-10 line 5 (DSH / provider tax): $11,257,316
- CMS S-10 line 30 (uncompensated care): $12,351,082
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$504,741 (6% of larger)
- Total expenses (IRS 990): $365,800,720
- Total operating expenses (CMS G-3): $360,604,092
- Home-county CDC SVI (2022): 77th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/710664687/202333199349305503/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=040004)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=710664687)

## Other ranked hospitals in Arkansas

- [St Bernards Medical Center](https://troveproject.com/hospitals/st-bernards-medical-center/index.md) (Jonesboro): IRS $10.0M, CMS $15.8M
- [Bhmc-Conway](https://troveproject.com/hospitals/bhmc-conway/index.md) (Conway): IRS $1.5M, CMS $3.7M
- [Nea Baptist Memorial Hospital](https://troveproject.com/hospitals/nea-baptist-memorial-hospital/index.md) (Jonesboro): IRS $6.5M, CMS $4.8M
- [Jefferson Regional Medical Center](https://troveproject.com/hospitals/jefferson-regional-medical-center/index.md) (Pine Bluff): IRS $2.7M, CMS $1.3M
- [Baxter Regional Medical Center](https://troveproject.com/hospitals/baxter-regional-medical-center/index.md) (Mountain Home): IRS $1.8M, CMS $1.1M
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
WHERE ein = '710664687';
```

Page: https://troveproject.com/hospitals/washington-regional-medical-center/ (updated 2026-12-10). All Arkansas hospitals: https://troveproject.com/hospitals/arkansas/. Not medical, legal, or financial advice.
