# University Of Tennessee Medical Cent charity care (Knoxville, Tennessee, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), University Of Tennessee Medical Cent in Knoxville, TN reported $49.0M ($49,011,370) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $49.3M ($49,317,850) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $306K larger than the IRS Schedule H figure (1% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $47,432,896 for uninsured patients (column 1) and $1,884,954 for insured patients (column 2).

The cost report also shows $34,404,482 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: University Of Tennessee Medical Cent
- Location: Knoxville, Tennessee
- EIN (IRS): 31-1626179
- CCN (CMS): 440015
- Ranked index position: #421 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $49,011,370
- IRS 990 Sch. H line 7a (c) gross: $49,011,370
- IRS 990 total community benefit: $81,411,217 (6.2% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $49,317,850
- CMS S-10 line 23 col 1 (uninsured): $47,432,896
- CMS S-10 line 23 col 2 (insured): $1,884,954
- CMS S-10 line 5 (DSH / provider tax): $34,404,482
- CMS S-10 line 30 (uncompensated care): $55,462,666
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): +$306,480 (1% of larger)
- Total expenses (IRS 990): $1,306,323,476
- Total operating expenses (CMS G-3): $1,268,205,310
- Home-county CDC SVI (2022): 37th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/311626179/202333199349301878/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=440015)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=311626179)

## Other ranked hospitals in Tennessee

- [Methodist H/C Memphis Hospt.](https://troveproject.com/hospitals/methodist-h-c-memphis-hospt/index.md) (Memphis): IRS $106.2M, CMS $131.6M
- [Saint Thomas West Hospital](https://troveproject.com/hospitals/saint-thomas-west-hospital/index.md) (Nashville): IRS $33.5M, CMS $51.5M
- [Saint Thomas Rutherford Hospital](https://troveproject.com/hospitals/saint-thomas-rutherford-hospital/index.md) (Murfreesboro): IRS $22.0M, CMS $35.6M
- [Fort Sanders Regional Medical Center](https://troveproject.com/hospitals/fort-sanders-regional-medical-center/index.md) (Knoxville): IRS $19.7M, CMS $16.0M
- [Baptist Mem Hospital Memphis](https://troveproject.com/hospitals/baptist-mem-hospital-memphis/index.md) (Memphis): IRS $40.6M, CMS $38.9M
- [Methodist Medical Center](https://troveproject.com/hospitals/methodist-medical-center/index.md) (Oak Ridge): IRS $8.2M, CMS $6.9M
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
WHERE ein = '311626179';
```

Page: https://troveproject.com/hospitals/university-of-tennessee-medical-cent/ (updated 2026-12-10). All Tennessee hospitals: https://troveproject.com/hospitals/tennessee/. Not medical, legal, or financial advice.
