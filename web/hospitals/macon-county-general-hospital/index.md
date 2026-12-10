# Macon County General Hospital charity care (Lafayette, Tennessee, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Macon County General Hospital in Lafayette, TN reported $1.2M ($1,171,419) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.1M ($1,145,831) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $26K larger than the CMS Worksheet S-10 figure (2% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $616,164 for uninsured patients (column 1) and $529,667 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Macon County General Hospital
- Location: Lafayette, Tennessee
- EIN (IRS): 62-0988604
- CCN (CMS): 441305
- Ranked index position: #478 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,171,419
- IRS 990 Sch. H line 7a (c) gross: $1,171,419
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $1,171,419 (5.9% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,145,831
- CMS S-10 line 23 col 1 (uninsured): $616,164
- CMS S-10 line 23 col 2 (insured): $529,667
- CMS S-10 line 30 (uncompensated care): $1,512,556
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled with audit
- Difference (CMS − IRS): −$25,588 (2% of larger)
- Total expenses (IRS 990): $19,927,902
- Total operating expenses (CMS G-3): $19,842,289
- Home-county CDC SVI (2022): 57th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/620988604/202442209349300429/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=441305)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=620988604)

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
WHERE ein = '620988604';
```

Page: https://troveproject.com/hospitals/macon-county-general-hospital/ (updated 2026-12-10). All Tennessee hospitals: https://troveproject.com/hospitals/tennessee/. Not medical, legal, or financial advice.
