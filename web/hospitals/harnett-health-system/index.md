# Harnett Health System charity care (Dunn, North Carolina, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Harnett Health System in Dunn, NC reported $8.2M ($8,195,060) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.4M ($7,426,808) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $768K larger than the CMS Worksheet S-10 figure (9% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $7,007,609 for uninsured patients (column 1) and $419,199 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Harnett Health System
- Location: Dunn, North Carolina
- EIN (IRS): 56-0603898
- CCN (CMS): 340071
- Ranked index position: #341 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,195,060
- IRS 990 Sch. H line 7a (c) gross: $8,195,060
- IRS 990 Sch. H line 7b Medicaid (net): $8,613,568
- IRS 990 total community benefit: $24,155,323 (18.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $7,426,808
- CMS S-10 line 23 col 1 (uninsured): $7,007,609
- CMS S-10 line 23 col 2 (insured): $419,199
- CMS S-10 line 30 (uncompensated care): $9,632,717
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$768,252 (9% of larger)
- Total expenses (IRS 990): $129,542,076
- Total operating expenses (CMS G-3): $129,542,073
- Home-county CDC SVI (2022): 74th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/560603898/202530449349301223/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=340071)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=560603898)

## Other ranked hospitals in North Carolina

- [High Point Medical Center](https://troveproject.com/hospitals/high-point-medical-center/index.md) (High Point): IRS $4.3M, CMS $8.9M
- [Forsyth Memorial Hospital  Inc](https://troveproject.com/hospitals/forsyth-memorial-hospital-inc/index.md) (Winston Salem): IRS $49.8M, CMS $45.8M
- [Lexington Memorial Hospital  Inc.](https://troveproject.com/hospitals/lexington-memorial-hospital-inc/index.md) (Lexington): IRS $1.2M, CMS $3.6M
- [Blue Ridge Healthcare Hospitals](https://troveproject.com/hospitals/blue-ridge-healthcare-hospitals/index.md) (Morganton): IRS $9.3M, CMS $7.0M
- [Adventhealth Hendersonville](https://troveproject.com/hospitals/adventhealth-hendersonville/index.md) (Hendersonville): IRS $4.3M, CMS $6.4M
- [Wrmc Hospital Operating Corporation](https://troveproject.com/hospitals/wrmc-hospital-operating-corporation/index.md) (North Wilkesboro): IRS $1.3M, CMS $2.8M
- [Medical Park Hospital](https://troveproject.com/hospitals/medical-park-hospital/index.md) (Winston-Salem): IRS $1.3M, CMS $1.2M
- [Presbyterian Hospital Matthews](https://troveproject.com/hospitals/presbyterian-hospital-matthews/index.md) (Matthews): IRS $7.8M, CMS $7.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '560603898';
```

Page: https://troveproject.com/hospitals/harnett-health-system/ (updated 2026-12-10). All North Carolina hospitals: https://troveproject.com/hospitals/north-carolina/. Not medical, legal, or financial advice.
