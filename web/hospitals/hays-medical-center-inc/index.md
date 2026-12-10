# Hays Medical Center  Inc. charity care (Hays, Kansas, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Hays Medical Center  Inc. in Hays, KS reported $1.8M ($1,774,551) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.3M ($2,311,756) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $537K larger than the IRS Schedule H figure (23% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $862,717 for uninsured patients (column 1) and $1,449,039 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Hays Medical Center  Inc.
- Location: Hays, Kansas
- EIN (IRS): 48-0559088
- CCN (CMS): 170013
- Ranked index position: #375 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,774,551
- IRS 990 Sch. H line 7a (c) gross: $1,774,551
- IRS 990 Sch. H line 7b Medicaid (net): $4,864,035
- IRS 990 total community benefit: $44,513,044 (18.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $2,311,756
- CMS S-10 line 23 col 1 (uninsured): $862,717
- CMS S-10 line 23 col 2 (insured): $1,449,039
- CMS S-10 line 30 (uncompensated care): $3,564,714
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: reopened
- Difference (CMS − IRS): +$537,205 (23% of larger)
- Total expenses (IRS 990): $241,789,820
- Total operating expenses (CMS G-3): $241,594,785
- Home-county CDC SVI (2022): 24th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/480559088/202411319349303941/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=170013)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=480559088)

## Other ranked hospitals in Kansas

- [Olathe Medical Center](https://troveproject.com/hospitals/olathe-medical-center/index.md) (Olathe): IRS $2.9M, CMS $9.5M
- [Adventhealth Shawnee Mission](https://troveproject.com/hospitals/adventhealth-shawnee-mission/index.md) (Shawnee Mission): IRS $14.3M, CMS $16.6M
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
WHERE ein = '480559088';
```

Page: https://troveproject.com/hospitals/hays-medical-center-inc/ (updated 2026-12-10). All Kansas hospitals: https://troveproject.com/hospitals/kansas/. Not medical, legal, or financial advice.
