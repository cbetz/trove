# Baptist Mem Hospital Union City charity care (Union City, Tennessee, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Baptist Mem Hospital Union City in Union City, TN reported $1.7M ($1,719,350) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.9M ($1,872,388) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $153K larger than the IRS Schedule H figure (8% of the larger figure).

On IRS Schedule H line 7a, Baptist Mem Hospital Union City reported $2,712,511 in gross expense (column c) minus $993,161 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,866,007 for uninsured patients (column 1) and $6,381 for insured patients (column 2).

The cost report also shows $2,806,707 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Baptist Mem Hospital Union City
- Location: Union City, Tennessee
- EIN (IRS): 62-1138045
- CCN (CMS): 440130
- Ranked index position: #458 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,719,350
- IRS 990 Sch. H line 7a (c) gross: $2,712,511
- IRS 990 Sch. H line 7a (d) offset: $993,161
- IRS 990 Sch. H line 7b Medicaid (net): $4,266,858
- IRS 990 total community benefit: $11,661,692 (23.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,872,388
- CMS S-10 line 23 col 1 (uninsured): $1,866,007
- CMS S-10 line 23 col 2 (insured): $6,381
- CMS S-10 line 5 (DSH / provider tax): $2,806,707
- CMS S-10 line 30 (uncompensated care): $2,790,643
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$153,038 (8% of larger)
- Total expenses (IRS 990): $49,485,513
- Total operating expenses (CMS G-3): $49,843,507
- Home-county CDC SVI (2022): 61st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/621138045/202422279349304207/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=440130)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=621138045)

## Other ranked hospitals in Tennessee

- [Methodist H/C Memphis Hospt.](https://troveproject.com/hospitals/methodist-h-c-memphis-hospt/index.md) (Memphis): IRS $106.2M, CMS $131.6M
- [Saint Thomas West Hospital](https://troveproject.com/hospitals/saint-thomas-west-hospital/index.md) (Nashville): IRS $33.5M, CMS $51.5M
- [Saint Thomas Rutherford Hospital](https://troveproject.com/hospitals/saint-thomas-rutherford-hospital/index.md) (Murfreesboro): IRS $22.0M, CMS $35.6M
- [Fort Sanders Regional Medical Center](https://troveproject.com/hospitals/fort-sanders-regional-medical-center/index.md) (Knoxville): IRS $19.7M, CMS $16.0M
- [Baptist Mem Hospital Memphis](https://troveproject.com/hospitals/baptist-mem-hospital-memphis/index.md) (Memphis): IRS $40.6M, CMS $38.9M
- [Methodist Medical Center](https://troveproject.com/hospitals/methodist-medical-center/index.md) (Oak Ridge): IRS $8.2M, CMS $6.9M
- [University Of Tennessee Medical Cent](https://troveproject.com/hospitals/university-of-tennessee-medical-cent/index.md) (Knoxville): IRS $49.0M, CMS $49.3M
- [Baptist Mem Hospital Tipton County](https://troveproject.com/hospitals/baptist-mem-hospital-tipton-county/index.md) (Covington): IRS $5.5M, CMS $5.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '621138045';
```

Page: https://troveproject.com/hospitals/baptist-mem-hospital-union-city/ (updated 2026-12-10). All Tennessee hospitals: https://troveproject.com/hospitals/tennessee/. Not medical, legal, or financial advice.
