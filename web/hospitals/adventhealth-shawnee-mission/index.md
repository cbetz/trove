# Adventhealth Shawnee Mission charity care (Shawnee Mission, Kansas, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Adventhealth Shawnee Mission in Shawnee Mission, KS reported $14.3M ($14,349,079) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $16.6M ($16,570,009) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.2M larger than the IRS Schedule H figure (13% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $16,020,587 for uninsured patients (column 1) and $549,422 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Adventhealth Shawnee Mission
- Location: Shawnee Mission, Kansas
- EIN (IRS): 48-0637331
- CCN (CMS): 170104
- Ranked index position: #192 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $14,349,079
- IRS 990 Sch. H line 7a (c) gross: $14,349,079
- IRS 990 Sch. H line 7b Medicaid (net): $12,243,400
- IRS 990 total community benefit: $27,982,324 (5.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $16,570,009
- CMS S-10 line 23 col 1 (uninsured): $16,020,587
- CMS S-10 line 23 col 2 (insured): $549,422
- CMS S-10 line 30 (uncompensated care): $20,447,274
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$2,220,930 (13% of larger)
- Total expenses (IRS 990): $558,359,822
- Total operating expenses (CMS G-3): $555,213,093
- Home-county CDC SVI (2022): 6th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/480637331/202343199349314054/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=170104)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=480637331)

## Other ranked hospitals in Kansas

- [Olathe Medical Center](https://troveproject.com/hospitals/olathe-medical-center/index.md) (Olathe): IRS $2.9M, CMS $9.5M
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
WHERE ein = '480637331';
```

Page: https://troveproject.com/hospitals/adventhealth-shawnee-mission/ (updated 2026-12-10). All Kansas hospitals: https://troveproject.com/hospitals/kansas/. Not medical, legal, or financial advice.
