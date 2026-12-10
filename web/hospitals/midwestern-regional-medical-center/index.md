# Midwestern Regional Medical Center charity care (Zion, Illinois, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Midwestern Regional Medical Center in Zion, IL reported $1.9M ($1,900,440) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.8M ($3,824,224) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.9M larger than the IRS Schedule H figure (50% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $14,686 for uninsured patients (column 1) and $3,809,538 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Midwestern Regional Medical Center
- Location: Zion, Illinois
- EIN (IRS): 36-2510771
- CCN (CMS): 140100
- Ranked index position: #216 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,900,440
- IRS 990 Sch. H line 7a (c) gross: $1,900,440
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $5,632,700 (2.8% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $3,824,224
- CMS S-10 line 23 col 1 (uninsured): $14,686
- CMS S-10 line 23 col 2 (insured): $3,809,538
- CMS S-10 line 30 (uncompensated care): $4,855,224
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,923,784 (50% of larger)
- Total expenses (IRS 990): $204,073,111
- Total operating expenses (CMS G-3): $199,630,734
- Home-county CDC SVI (2022): 48th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/362510771/202412269349301616/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=140100)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=362510771)

## Other ranked hospitals in Illinois

- [University Of Chicago Hospitals](https://troveproject.com/hospitals/university-of-chicago-hospitals/index.md) (Chicago): IRS $23.0M, CMS $30.7M
- [Carle Foundation Hospital](https://troveproject.com/hospitals/carle-foundation-hospital/index.md) (Urbana): IRS $13.5M, CMS $20.4M
- [Swedishamerican Hospital](https://troveproject.com/hospitals/swedishamerican-hospital/index.md) (Rockford): IRS $8.8M, CMS $13.9M
- [Alexian Brothers Medical Center](https://troveproject.com/hospitals/alexian-brothers-medical-center/index.md) (Elk Grove Village): IRS $6.6M, CMS $11.5M
- [St. Alexius Medical Center](https://troveproject.com/hospitals/st-alexius-medical-center/index.md) (Hoffman Estates): IRS $7.8M, CMS $12.7M
- [Adventist Bolingbrook Hospital](https://troveproject.com/hospitals/adventist-bolingbrook-hospital/index.md) (Bolingbrook): IRS $4.8M, CMS $9.4M
- [Silver Cross Hospital](https://troveproject.com/hospitals/silver-cross-hospital/index.md) (New Lenox): IRS $2.5M, CMS $5.2M
- [Anderson Hospital](https://troveproject.com/hospitals/anderson-hospital/index.md) (Maryville): IRS $1.0M, CMS $3.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '362510771';
```

Page: https://troveproject.com/hospitals/midwestern-regional-medical-center/ (updated 2026-12-10). All Illinois hospitals: https://troveproject.com/hospitals/illinois/. Not medical, legal, or financial advice.
