# Monongalia General Hospital charity care (Morgantown, West Virginia, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Monongalia General Hospital in Morgantown, WV reported $6.4M ($6,430,882) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.5M ($1,471,986) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $5.0M larger than the CMS Worksheet S-10 figure (77% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $877,899 for uninsured patients (column 1) and $594,087 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Monongalia General Hospital
- Location: Morgantown, West Virginia
- EIN (IRS): 23-7441353
- CCN (CMS): 510024
- Ranked index position: #103 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,430,882
- IRS 990 Sch. H line 7a (c) gross: $6,430,882
- IRS 990 Sch. H line 7b Medicaid (net): $16,153,850
- IRS 990 total community benefit: $23,743,283 (14.0% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,471,986
- CMS S-10 line 23 col 1 (uninsured): $877,899
- CMS S-10 line 23 col 2 (insured): $594,087
- CMS S-10 line 30 (uncompensated care): $1,556,816
- CMS cost report period: 2022-07-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$4,958,896 (77% of larger)
- Total expenses (IRS 990): $170,075,507
- Total operating expenses (CMS G-3): $163,300,997
- Home-county CDC SVI (2022): 33rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/237441353/202313199349319991/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=510024)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=237441353)

## Other ranked hospitals in West Virginia

- [Charleston Area Medical Center  Inc.](https://troveproject.com/hospitals/charleston-area-medical-center-inc/index.md) (Charleston): IRS $12.3M, CMS $1.4M
- [West Virginia University Hospitals](https://troveproject.com/hospitals/west-virginia-university-hospitals/index.md) (Morgantown): IRS $11.7M, CMS $3.9M
- [United Hospital Center](https://troveproject.com/hospitals/united-hospital-center/index.md) (Bridgeport): IRS $3.5M, CMS $6.9M
- [Camden-Clark Memorial Hospital](https://troveproject.com/hospitals/camden-clark-memorial-hospital/index.md) (Parkersburg): IRS $1.9M, CMS $2.9M
- [City Hospital Inc.](https://troveproject.com/hospitals/city-hospital-inc/index.md) (Martinsburg): IRS $2.3M, CMS $1.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '237441353';
```

Page: https://troveproject.com/hospitals/monongalia-general-hospital/ (updated 2026-12-10). All West Virginia hospitals: https://troveproject.com/hospitals/west-virginia/. Not medical, legal, or financial advice.
