# Paulding Medical Center charity care (Hiram, Georgia, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Paulding Medical Center in Hiram, GA reported $17.6M ($17,613,385) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $21.1M ($21,102,552) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $3.5M larger than the IRS Schedule H figure (17% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $17,519,903 for uninsured patients (column 1) and $3,582,649 for insured patients (column 2).

The cost report also shows $5,820,928 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Paulding Medical Center
- Location: Hiram, Georgia
- EIN (IRS): 58-2095884
- CCN (CMS): 110042
- Ranked index position: #143 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $17,613,385
- IRS 990 Sch. H line 7a (c) gross: $17,613,385
- IRS 990 Sch. H line 7b Medicaid (net): $3,257,599
- IRS 990 total community benefit: $21,006,724 (8.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $21,102,552
- CMS S-10 line 23 col 1 (uninsured): $17,519,903
- CMS S-10 line 23 col 2 (insured): $3,582,649
- CMS S-10 line 5 (DSH / provider tax): $5,820,928
- CMS S-10 line 30 (uncompensated care): $25,252,217
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$3,489,167 (17% of larger)
- Total expenses (IRS 990): $250,396,992
- Total operating expenses (CMS G-3): $262,632,692
- Home-county CDC SVI (2022): 14th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/582095884/202441369349310344/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=110042)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=582095884)

## Other ranked hospitals in Georgia

- [Southeastern Regional Medical Center](https://troveproject.com/hospitals/southeastern-regional-medical-center/index.md) (Newnan): IRS $6.6M, CMS $17.5M
- [Hamilton Medical Center](https://troveproject.com/hospitals/hamilton-medical-center/index.md) (Dalton): IRS $16.9M, CMS $7.8M
- [Tanner Medical Center](https://troveproject.com/hospitals/tanner-medical-center/index.md) (Carrollton): IRS $10.8M, CMS $18.3M
- [Phoebe Putney Memorial Hospital](https://troveproject.com/hospitals/phoebe-putney-memorial-hospital/index.md) (Albany): IRS $46.1M, CMS $41.3M
- [Atlanta Medical Center](https://troveproject.com/hospitals/atlanta-medical-center/index.md) (Atlanta): IRS $16.8M, CMS $15.0M
- [West Georgia Medical Center](https://troveproject.com/hospitals/west-georgia-medical-center/index.md) (Lagrange): IRS $19.0M, CMS $20.3M
- [Phoebe Sumter Medical Center  Inc.](https://troveproject.com/hospitals/phoebe-sumter-medical-center-inc/index.md) (Americus): IRS $4.9M, CMS $5.8M
- [Upson Regional Medical Center](https://troveproject.com/hospitals/upson-regional-medical-center/index.md) (Thomaston): IRS $3.0M, CMS $3.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '582095884';
```

Page: https://troveproject.com/hospitals/paulding-medical-center/ (updated 2026-12-10). All Georgia hospitals: https://troveproject.com/hospitals/georgia/. Not medical, legal, or financial advice.
