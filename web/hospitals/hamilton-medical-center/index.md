# Hamilton Medical Center charity care (Dalton, Georgia, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Hamilton Medical Center in Dalton, GA reported $16.9M ($16,904,149) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.8M ($7,776,065) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $9.1M larger than the CMS Worksheet S-10 figure (54% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $7,776,065 for uninsured patients (column 1) and not reported for insured patients (column 2).

The cost report also shows $9,557,280 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Hamilton Medical Center
- Location: Dalton, Georgia
- EIN (IRS): 58-1519911
- CCN (CMS): 110001
- Ranked index position: #47 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $16,904,149
- IRS 990 Sch. H line 7a (c) gross: $16,904,149
- IRS 990 Sch. H line 7b Medicaid (net): $5,404,444
- IRS 990 total community benefit: $24,604,229 (6.8% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $7,776,065
- CMS S-10 line 23 col 1 (uninsured): $7,776,065
- CMS S-10 line 5 (DSH / provider tax): $9,557,280
- CMS S-10 line 30 (uncompensated care): $29,664,454
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$9,128,084 (54% of larger)
- Total expenses (IRS 990): $359,854,691
- Total operating expenses (CMS G-3): $358,748,334
- Home-county CDC SVI (2022): 88th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/581519911/202412279349300446/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=110001)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=581519911)

## Other ranked hospitals in Georgia

- [Southeastern Regional Medical Center](https://troveproject.com/hospitals/southeastern-regional-medical-center/index.md) (Newnan): IRS $6.6M, CMS $17.5M
- [Tanner Medical Center](https://troveproject.com/hospitals/tanner-medical-center/index.md) (Carrollton): IRS $10.8M, CMS $18.3M
- [Phoebe Putney Memorial Hospital](https://troveproject.com/hospitals/phoebe-putney-memorial-hospital/index.md) (Albany): IRS $46.1M, CMS $41.3M
- [Paulding Medical Center](https://troveproject.com/hospitals/paulding-medical-center/index.md) (Hiram): IRS $17.6M, CMS $21.1M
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
WHERE ein = '581519911';
```

Page: https://troveproject.com/hospitals/hamilton-medical-center/ (updated 2026-12-10). All Georgia hospitals: https://troveproject.com/hospitals/georgia/. Not medical, legal, or financial advice.
