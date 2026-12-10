# Fort Sanders Regional Medical Center charity care (Knoxville, Tennessee, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Fort Sanders Regional Medical Center in Knoxville, TN reported $19.7M ($19,674,902) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $16.0M ($15,964,006) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $3.7M larger than the CMS Worksheet S-10 figure (19% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $15,260,871 for uninsured patients (column 1) and $703,135 for insured patients (column 2).

The cost report also shows $57,458 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Fort Sanders Regional Medical Center
- Location: Knoxville, Tennessee
- EIN (IRS): 62-0528340
- CCN (CMS): 440125
- Ranked index position: #138 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $19,674,902
- IRS 990 Sch. H line 7a (c) gross: $19,674,902
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $21,279,190
- IRS 990 total community benefit: $67,719,823 (17.1% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $15,964,006
- CMS S-10 line 23 col 1 (uninsured): $15,260,871
- CMS S-10 line 23 col 2 (insured): $703,135
- CMS S-10 line 5 (DSH / provider tax): $57,458
- CMS S-10 line 30 (uncompensated care): $22,172,030
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$3,710,896 (19% of larger)
- Total expenses (IRS 990): $396,190,451
- Total operating expenses (CMS G-3): $378,812,406
- Home-county CDC SVI (2022): 37th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/620528340/202323179349305442/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=440125)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=620528340)

## Other ranked hospitals in Tennessee

- [Methodist H/C Memphis Hospt.](https://troveproject.com/hospitals/methodist-h-c-memphis-hospt/index.md) (Memphis): IRS $106.2M, CMS $131.6M
- [Saint Thomas West Hospital](https://troveproject.com/hospitals/saint-thomas-west-hospital/index.md) (Nashville): IRS $33.5M, CMS $51.5M
- [Saint Thomas Rutherford Hospital](https://troveproject.com/hospitals/saint-thomas-rutherford-hospital/index.md) (Murfreesboro): IRS $22.0M, CMS $35.6M
- [Baptist Mem Hospital Memphis](https://troveproject.com/hospitals/baptist-mem-hospital-memphis/index.md) (Memphis): IRS $40.6M, CMS $38.9M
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
WHERE ein = '620528340';
```

Page: https://troveproject.com/hospitals/fort-sanders-regional-medical-center/ (updated 2026-12-10). All Tennessee hospitals: https://troveproject.com/hospitals/tennessee/. Not medical, legal, or financial advice.
