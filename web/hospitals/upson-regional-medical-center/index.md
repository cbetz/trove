# Upson Regional Medical Center charity care (Thomaston, Georgia, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Upson Regional Medical Center in Thomaston, GA reported $3.0M ($2,954,641) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.3M ($3,330,454) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $376K larger than the IRS Schedule H figure (11% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,458,329 for uninsured patients (column 1) and $872,125 for insured patients (column 2).

The cost report also shows $4,081,498 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Upson Regional Medical Center
- Location: Thomaston, Georgia
- EIN (IRS): 58-1734026
- CCN (CMS): 110002
- Ranked index position: #400 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,954,641
- IRS 990 Sch. H line 7a (c) gross: $2,954,641
- IRS 990 Sch. H line 7b Medicaid (net): $1,897,455
- IRS 990 total community benefit: $14,576,311 (12.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,330,454
- CMS S-10 line 23 col 1 (uninsured): $2,458,329
- CMS S-10 line 23 col 2 (insured): $872,125
- CMS S-10 line 5 (DSH / provider tax): $4,081,498
- CMS S-10 line 30 (uncompensated care): $8,209,977
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$375,813 (11% of larger)
- Total expenses (IRS 990): $115,651,304
- Total operating expenses (CMS G-3): $117,338,212
- Home-county CDC SVI (2022): 65th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/581734026/202323069349300112/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=110002)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=581734026)

## Other ranked hospitals in Georgia

- [Southeastern Regional Medical Center](https://troveproject.com/hospitals/southeastern-regional-medical-center/index.md) (Newnan): IRS $6.6M, CMS $17.5M
- [Hamilton Medical Center](https://troveproject.com/hospitals/hamilton-medical-center/index.md) (Dalton): IRS $16.9M, CMS $7.8M
- [Tanner Medical Center](https://troveproject.com/hospitals/tanner-medical-center/index.md) (Carrollton): IRS $10.8M, CMS $18.3M
- [Phoebe Putney Memorial Hospital](https://troveproject.com/hospitals/phoebe-putney-memorial-hospital/index.md) (Albany): IRS $46.1M, CMS $41.3M
- [Paulding Medical Center](https://troveproject.com/hospitals/paulding-medical-center/index.md) (Hiram): IRS $17.6M, CMS $21.1M
- [Atlanta Medical Center](https://troveproject.com/hospitals/atlanta-medical-center/index.md) (Atlanta): IRS $16.8M, CMS $15.0M
- [West Georgia Medical Center](https://troveproject.com/hospitals/west-georgia-medical-center/index.md) (Lagrange): IRS $19.0M, CMS $20.3M
- [Phoebe Sumter Medical Center  Inc.](https://troveproject.com/hospitals/phoebe-sumter-medical-center-inc/index.md) (Americus): IRS $4.9M, CMS $5.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '581734026';
```

Page: https://troveproject.com/hospitals/upson-regional-medical-center/ (updated 2026-12-10). All Georgia hospitals: https://troveproject.com/hospitals/georgia/. Not medical, legal, or financial advice.
