# Olathe Medical Center charity care (Olathe, Kansas, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Olathe Medical Center in Olathe, KS reported $2.9M ($2,861,020) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $9.5M ($9,546,079) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $6.7M larger than the IRS Schedule H figure (70% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $9,108,796 for uninsured patients (column 1) and $437,283 for insured patients (column 2).

The cost report also shows $4,170,515 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Olathe Medical Center
- Location: Olathe, Kansas
- EIN (IRS): 48-0577664
- CCN (CMS): 170049
- Ranked index position: #78 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,861,020
- IRS 990 Sch. H line 7a (c) gross: $2,861,020
- IRS 990 Sch. H line 7b Medicaid (net): $5,890,986
- IRS 990 total community benefit: $10,360,882 (3.4% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $9,546,079
- CMS S-10 line 23 col 1 (uninsured): $9,108,796
- CMS S-10 line 23 col 2 (insured): $437,283
- CMS S-10 line 5 (DSH / provider tax): $4,170,515
- CMS S-10 line 30 (uncompensated care): $14,540,876
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$6,685,059 (70% of larger)
- Total expenses (IRS 990): $302,152,273
- Total operating expenses (CMS G-3): $290,463,838
- Home-county CDC SVI (2022): 6th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/480577664/202343199349317964/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=170049)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=480577664)

## Other ranked hospitals in Kansas

- [Adventhealth Shawnee Mission](https://troveproject.com/hospitals/adventhealth-shawnee-mission/index.md) (Shawnee Mission): IRS $14.3M, CMS $16.6M
- [Hays Medical Center  Inc.](https://troveproject.com/hospitals/hays-medical-center-inc/index.md) (Hays): IRS $1.8M, CMS $2.3M
- [Via Christi Hosp. Wichita St. Teresa](https://troveproject.com/hospitals/via-christi-hosp-wichita-st-teresa/index.md) (Wichita): IRS $1.8M, CMS $1.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '480577664';
```

Page: https://troveproject.com/hospitals/olathe-medical-center/ (updated 2026-12-10). All Kansas hospitals: https://troveproject.com/hospitals/kansas/. Not medical, legal, or financial advice.
