# Capital Region Medical Center charity care (Jefferson City, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Capital Region Medical Center in Jefferson City, MO reported $4.5M ($4,463,224) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.2M ($5,213,000) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $750K larger than the IRS Schedule H figure (14% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $3,063,141 for uninsured patients (column 1) and $2,149,859 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Capital Region Medical Center
- Location: Jefferson City, Missouri
- EIN (IRS): 44-0546366
- CCN (CMS): 260047
- Ranked index position: #344 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,463,224
- IRS 990 Sch. H line 7a (c) gross: $4,463,224
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $13,699,329
- IRS 990 total community benefit: $19,175,885 (7.3% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $5,213,000
- CMS S-10 line 23 col 1 (uninsured): $3,063,141
- CMS S-10 line 23 col 2 (insured): $2,149,859
- CMS S-10 line 30 (uncompensated care): $9,090,829
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$749,776 (14% of larger)
- Total expenses (IRS 990): $263,388,160
- Total operating expenses (CMS G-3): $263,735,754
- Home-county CDC SVI (2022): 20th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/440546366/202441349349303439/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=260047)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=440546366)

## Other ranked hospitals in Missouri

- [Ssm Saint Louis University Hospital](https://troveproject.com/hospitals/ssm-saint-louis-university-hospital/index.md) (St Louis): IRS $11.3M, CMS $20.5M
- [Heartland Regional Medical Center](https://troveproject.com/hospitals/heartland-regional-medical-center/index.md) (St Joseph): IRS $17.8M, CMS $26.1M
- [Coxhealth](https://troveproject.com/hospitals/coxhealth/index.md) (Springfield): IRS $25.5M, CMS $20.9M
- [Ssm Health-St. Marys-Jefferson City](https://troveproject.com/hospitals/ssm-health-st-marys-jefferson-city/index.md) (Jefferson City): IRS $1.3M, CMS $3.0M
- [St. Lukes Hospital](https://troveproject.com/hospitals/st-lukes-hospital/index.md) (Chesterfield): IRS $3.0M, CMS $4.2M
- [Boone Hospital Center](https://troveproject.com/hospitals/boone-hospital-center/index.md) (Columbia): IRS $1.7M, CMS $2.9M
- [Cox Medical Center Branson](https://troveproject.com/hospitals/cox-medical-center-branson/index.md) (Branson): IRS $6.0M, CMS $5.0M
- [Freeman Neosho Hospital](https://troveproject.com/hospitals/freeman-neosho-hospital/index.md) (Neosho): IRS $1.1M, CMS $1.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '440546366';
```

Page: https://troveproject.com/hospitals/capital-region-medical-center/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
