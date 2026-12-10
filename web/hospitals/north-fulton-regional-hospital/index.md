# North Fulton Regional Hospital charity care (Roswell, Georgia, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), North Fulton Regional Hospital in Roswell, GA reported $23.4M ($23,358,761) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $23.6M ($23,634,358) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $276K larger than the IRS Schedule H figure (1% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $22,733,342 for uninsured patients (column 1) and $901,016 for insured patients (column 2).

The cost report also shows $8,170,498 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: North Fulton Regional Hospital
- Location: Roswell, Georgia
- EIN (IRS): 81-0851756
- CCN (CMS): 110198
- Ranked index position: #428 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $23,358,761
- IRS 990 Sch. H line 7a (c) gross: $23,358,761
- IRS 990 Sch. H line 7b Medicaid (net): $1,924,561
- IRS 990 total community benefit: $25,415,623 (8.9% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $23,634,358
- CMS S-10 line 23 col 1 (uninsured): $22,733,342
- CMS S-10 line 23 col 2 (insured): $901,016
- CMS S-10 line 5 (DSH / provider tax): $8,170,498
- CMS S-10 line 30 (uncompensated care): $29,141,759
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$275,597 (1% of larger)
- Total expenses (IRS 990): $287,116,184
- Total operating expenses (CMS G-3): $298,909,581
- Home-county CDC SVI (2022): 66th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/810851756/202401369349310235/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=110198)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=810851756)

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
WHERE ein = '810851756';
```

Page: https://troveproject.com/hospitals/north-fulton-regional-hospital/ (updated 2026-12-10). All Georgia hospitals: https://troveproject.com/hospitals/georgia/. Not medical, legal, or financial advice.
