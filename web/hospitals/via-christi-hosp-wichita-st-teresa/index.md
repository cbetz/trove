# Via Christi Hosp. Wichita St. Teresa charity care (Wichita, Kansas, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Via Christi Hosp. Wichita St. Teresa in Wichita, KS reported $1.8M ($1,759,425) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.8M ($1,813,213) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $54K larger than the IRS Schedule H figure (3% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,174,791 for uninsured patients (column 1) and $638,422 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Via Christi Hosp. Wichita St. Teresa
- Location: Wichita, Kansas
- EIN (IRS): 27-1965272
- CCN (CMS): 170200
- Ranked index position: #476 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,759,425
- IRS 990 Sch. H line 7a (c) gross: $1,759,425
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $1,831,928 (4.0% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,813,213
- CMS S-10 line 23 col 1 (uninsured): $1,174,791
- CMS S-10 line 23 col 2 (insured): $638,422
- CMS S-10 line 30 (uncompensated care): $2,520,620
- CMS cost report period: 2022-08-01 to 2023-07-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$53,788 (3% of larger)
- Total expenses (IRS 990): $45,418,176
- Total operating expenses (CMS G-3): $45,864,459
- Home-county CDC SVI (2022): 73rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/271965272/202401349349308850/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=170200)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=271965272)

## Other ranked hospitals in Kansas

- [Olathe Medical Center](https://troveproject.com/hospitals/olathe-medical-center/index.md) (Olathe): IRS $2.9M, CMS $9.5M
- [Adventhealth Shawnee Mission](https://troveproject.com/hospitals/adventhealth-shawnee-mission/index.md) (Shawnee Mission): IRS $14.3M, CMS $16.6M
- [Hays Medical Center  Inc.](https://troveproject.com/hospitals/hays-medical-center-inc/index.md) (Hays): IRS $1.8M, CMS $2.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '271965272';
```

Page: https://troveproject.com/hospitals/via-christi-hosp-wichita-st-teresa/ (updated 2026-12-10). All Kansas hospitals: https://troveproject.com/hospitals/kansas/. Not medical, legal, or financial advice.
