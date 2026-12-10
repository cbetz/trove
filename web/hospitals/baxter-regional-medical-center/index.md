# Baxter Regional Medical Center charity care (Mountain Home, Arkansas, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Baxter Regional Medical Center in Mountain Home, AR reported $1.8M ($1,837,358) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.1M ($1,135,741) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $702K larger than the CMS Worksheet S-10 figure (38% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $319,063 for uninsured patients (column 1) and $816,678 for insured patients (column 2).

The cost report also shows $7,352,244 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Baxter Regional Medical Center
- Location: Mountain Home, Arkansas
- EIN (IRS): 71-0561765
- CCN (CMS): 040027
- Ranked index position: #348 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,837,358
- IRS 990 Sch. H line 7a (c) gross: $1,837,358
- IRS 990 Sch. H line 7b Medicaid (net): $8,498,206
- IRS 990 total community benefit: $14,118,968 (4.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,135,741
- CMS S-10 line 23 col 1 (uninsured): $319,063
- CMS S-10 line 23 col 2 (insured): $816,678
- CMS S-10 line 5 (DSH / provider tax): $7,352,244
- CMS S-10 line 30 (uncompensated care): $3,439,840
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$701,617 (38% of larger)
- Total expenses (IRS 990): $293,667,584
- Total operating expenses (CMS G-3): $290,006,065
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/710561765/202303179349309410/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=040027)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=710561765)

## Other ranked hospitals in Arkansas

- [St Bernards Medical Center](https://troveproject.com/hospitals/st-bernards-medical-center/index.md) (Jonesboro): IRS $10.0M, CMS $15.8M
- [Bhmc-Conway](https://troveproject.com/hospitals/bhmc-conway/index.md) (Conway): IRS $1.5M, CMS $3.7M
- [Nea Baptist Memorial Hospital](https://troveproject.com/hospitals/nea-baptist-memorial-hospital/index.md) (Jonesboro): IRS $6.5M, CMS $4.8M
- [Jefferson Regional Medical Center](https://troveproject.com/hospitals/jefferson-regional-medical-center/index.md) (Pine Bluff): IRS $2.7M, CMS $1.3M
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
WHERE ein = '710561765';
```

Page: https://troveproject.com/hospitals/baxter-regional-medical-center/ (updated 2026-12-10). All Arkansas hospitals: https://troveproject.com/hospitals/arkansas/. Not medical, legal, or financial advice.
