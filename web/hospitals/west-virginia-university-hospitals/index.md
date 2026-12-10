# West Virginia University Hospitals charity care (Morgantown, West Virginia, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), West Virginia University Hospitals in Morgantown, WV reported $11.7M ($11,679,422) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.9M ($3,926,295) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $7.8M larger than the CMS Worksheet S-10 figure (66% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,139,513 for uninsured patients (column 1) and $2,786,782 for insured patients (column 2).

The cost report also shows $20,488,579 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: West Virginia University Hospitals
- Location: Morgantown, West Virginia
- EIN (IRS): 55-0643304
- CCN (CMS): 510001
- Ranked index position: #60 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $11,679,422
- IRS 990 Sch. H line 7a (c) gross: $11,679,422
- IRS 990 Sch. H line 7b Medicaid (net): $184,273,249
- IRS 990 total community benefit: $222,042,022 (12.5% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,926,295
- CMS S-10 line 23 col 1 (uninsured): $1,139,513
- CMS S-10 line 23 col 2 (insured): $2,786,782
- CMS S-10 line 5 (DSH / provider tax): $20,488,579
- CMS S-10 line 30 (uncompensated care): $12,198,675
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$7,753,127 (66% of larger)
- Total expenses (IRS 990): $1,779,412,941
- Total operating expenses (CMS G-3): $1,742,947,000
- Home-county CDC SVI (2022): 33rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/550643304/202313189349311871/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=510001)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=550643304)

## Other ranked hospitals in West Virginia

- [Charleston Area Medical Center  Inc.](https://troveproject.com/hospitals/charleston-area-medical-center-inc/index.md) (Charleston): IRS $12.3M, CMS $1.4M
- [Monongalia General Hospital](https://troveproject.com/hospitals/monongalia-general-hospital/index.md) (Morgantown): IRS $6.4M, CMS $1.5M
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
WHERE ein = '550643304';
```

Page: https://troveproject.com/hospitals/west-virginia-university-hospitals/ (updated 2026-12-10). All West Virginia hospitals: https://troveproject.com/hospitals/west-virginia/. Not medical, legal, or financial advice.
