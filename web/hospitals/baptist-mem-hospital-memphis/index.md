# Baptist Mem Hospital Memphis charity care (Memphis, Tennessee, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Baptist Mem Hospital Memphis in Memphis, TN reported $40.6M ($40,614,404) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $38.9M ($38,859,134) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.8M larger than the CMS Worksheet S-10 figure (4% of the larger figure).

On IRS Schedule H line 7a, Baptist Mem Hospital Memphis reported $52,025,799 in gross expense (column c) minus $11,411,395 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $38,338,645 for uninsured patients (column 1) and $520,489 for insured patients (column 2).

The cost report also shows $23,401,954 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Baptist Mem Hospital Memphis
- Location: Memphis, Tennessee
- EIN (IRS): 62-0123940
- CCN (CMS): 440048
- Ranked index position: #233 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $40,614,404
- IRS 990 Sch. H line 7a (c) gross: $52,025,799
- IRS 990 Sch. H line 7a (d) offset: $11,411,395
- IRS 990 Sch. H line 7b Medicaid (net): $66,268,548
- IRS 990 total community benefit: $202,746,855 (22.3% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $38,859,134
- CMS S-10 line 23 col 1 (uninsured): $38,338,645
- CMS S-10 line 23 col 2 (insured): $520,489
- CMS S-10 line 5 (DSH / provider tax): $23,401,954
- CMS S-10 line 30 (uncompensated care): $56,613,837
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$1,755,270 (4% of larger)
- Total expenses (IRS 990): $907,837,723
- Total operating expenses (CMS G-3): $906,341,265
- Home-county CDC SVI (2022): 87th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/620123940/202412279349303936/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=440048)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=620123940)

## Other ranked hospitals in Tennessee

- [Methodist H/C Memphis Hospt.](https://troveproject.com/hospitals/methodist-h-c-memphis-hospt/index.md) (Memphis): IRS $106.2M, CMS $131.6M
- [Saint Thomas West Hospital](https://troveproject.com/hospitals/saint-thomas-west-hospital/index.md) (Nashville): IRS $33.5M, CMS $51.5M
- [Saint Thomas Rutherford Hospital](https://troveproject.com/hospitals/saint-thomas-rutherford-hospital/index.md) (Murfreesboro): IRS $22.0M, CMS $35.6M
- [Fort Sanders Regional Medical Center](https://troveproject.com/hospitals/fort-sanders-regional-medical-center/index.md) (Knoxville): IRS $19.7M, CMS $16.0M
- [Methodist Medical Center](https://troveproject.com/hospitals/methodist-medical-center/index.md) (Oak Ridge): IRS $8.2M, CMS $6.9M
- [University Of Tennessee Medical Cent](https://troveproject.com/hospitals/university-of-tennessee-medical-cent/index.md) (Knoxville): IRS $49.0M, CMS $49.3M
- [Baptist Mem Hospital Tipton County](https://troveproject.com/hospitals/baptist-mem-hospital-tipton-county/index.md) (Covington): IRS $5.5M, CMS $5.2M
- [Baptist Mem Hospital Huntingdon](https://troveproject.com/hospitals/baptist-mem-hospital-huntingdon/index.md) (Huntingdon): IRS $1.5M, CMS $1.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '620123940';
```

Page: https://troveproject.com/hospitals/baptist-mem-hospital-memphis/ (updated 2026-12-10). All Tennessee hospitals: https://troveproject.com/hospitals/tennessee/. Not medical, legal, or financial advice.
