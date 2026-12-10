# Catholic Medical Center charity care (Manchester, New Hampshire, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Catholic Medical Center in Manchester, NH reported $5.8M ($5,802,267) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.2M ($6,167,600) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $365K larger than the IRS Schedule H figure (6% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $5,144,617 for uninsured patients (column 1) and $1,022,983 for insured patients (column 2).

The cost report also shows $23,814,464 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Catholic Medical Center
- Location: Manchester, New Hampshire
- EIN (IRS): 02-0315693
- CCN (CMS): 300034
- Ranked index position: #405 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,802,267
- IRS 990 Sch. H line 7a (c) gross: $5,802,267
- IRS 990 Sch. H line 7b Medicaid (net): $25,968,360
- IRS 990 total community benefit: $39,476,586 (7.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $6,167,600
- CMS S-10 line 23 col 1 (uninsured): $5,144,617
- CMS S-10 line 23 col 2 (insured): $1,022,983
- CMS S-10 line 5 (DSH / provider tax): $23,814,464
- CMS S-10 line 30 (uncompensated care): $9,446,180
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$365,333 (6% of larger)
- Total expenses (IRS 990): $530,973,938
- Total operating expenses (CMS G-3): $516,926,781
- Home-county CDC SVI (2022): 22nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/20315693/202402279349301200/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=300034)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=20315693)

## Other ranked hospitals in New Hampshire

- [Elliot Hospital](https://troveproject.com/hospitals/elliot-hospital/index.md) (Manchester): IRS $9.3M, CMS $16.5M
- [Mary Hitchcock Memorial Hosp](https://troveproject.com/hospitals/mary-hitchcock-memorial-hosp/index.md) (Lebanon): IRS $7.4M, CMS $14.0M
- [Concord Hospital  Inc.](https://troveproject.com/hospitals/concord-hospital-inc/index.md) (Concord): IRS $2.0M, CMS $7.3M
- [Southern Nh Medical Center](https://troveproject.com/hospitals/southern-nh-medical-center/index.md) (Nashua): IRS $1.6M, CMS $6.0M
- [Cheshire Medical Center](https://troveproject.com/hospitals/cheshire-medical-center/index.md) (Keene): IRS $2.3M, CMS $4.2M
- [Valley Regional Hospital](https://troveproject.com/hospitals/valley-regional-hospital/index.md) (Claremont): IRS $1.9M, CMS $1.2M
- [St. Joseph Hospital](https://troveproject.com/hospitals/st-joseph-hospital-nh/index.md) (Nashua): IRS $1.4M, CMS $1.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '020315693';
```

Page: https://troveproject.com/hospitals/catholic-medical-center/ (updated 2026-12-10). All New Hampshire hospitals: https://troveproject.com/hospitals/new-hampshire/. Not medical, legal, or financial advice.
