# Adventhealth Hendersonville charity care (Hendersonville, North Carolina, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Adventhealth Hendersonville in Hendersonville, NC reported $4.3M ($4,257,436) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.4M ($6,381,445) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.1M larger than the IRS Schedule H figure (33% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $5,944,783 for uninsured patients (column 1) and $436,662 for insured patients (column 2).

The cost report also shows $1,025,343 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Adventhealth Hendersonville
- Location: Hendersonville, North Carolina
- EIN (IRS): 56-0543246
- CCN (CMS): 340023
- Ranked index position: #196 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,257,436
- IRS 990 Sch. H line 7a (c) gross: $4,257,436
- IRS 990 Sch. H line 7b Medicaid (net): $6,605,580
- IRS 990 total community benefit: $11,516,893 (4.9% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $6,381,445
- CMS S-10 line 23 col 1 (uninsured): $5,944,783
- CMS S-10 line 23 col 2 (insured): $436,662
- CMS S-10 line 5 (DSH / provider tax): $1,025,343
- CMS S-10 line 30 (uncompensated care): $8,921,096
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$2,124,009 (33% of larger)
- Total expenses (IRS 990): $237,005,287
- Total operating expenses (CMS G-3): $236,510,693
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/560543246/202333199349316628/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=340023)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=560543246)

## Other ranked hospitals in North Carolina

- [High Point Medical Center](https://troveproject.com/hospitals/high-point-medical-center/index.md) (High Point): IRS $4.3M, CMS $8.9M
- [Forsyth Memorial Hospital  Inc](https://troveproject.com/hospitals/forsyth-memorial-hospital-inc/index.md) (Winston Salem): IRS $49.8M, CMS $45.8M
- [Lexington Memorial Hospital  Inc.](https://troveproject.com/hospitals/lexington-memorial-hospital-inc/index.md) (Lexington): IRS $1.2M, CMS $3.6M
- [Blue Ridge Healthcare Hospitals](https://troveproject.com/hospitals/blue-ridge-healthcare-hospitals/index.md) (Morganton): IRS $9.3M, CMS $7.0M
- [Wrmc Hospital Operating Corporation](https://troveproject.com/hospitals/wrmc-hospital-operating-corporation/index.md) (North Wilkesboro): IRS $1.3M, CMS $2.8M
- [Harnett Health System](https://troveproject.com/hospitals/harnett-health-system/index.md) (Dunn): IRS $8.2M, CMS $7.4M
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
WHERE ein = '560543246';
```

Page: https://troveproject.com/hospitals/adventhealth-hendersonville/ (updated 2026-12-10). All North Carolina hospitals: https://troveproject.com/hospitals/north-carolina/. Not medical, legal, or financial advice.
