# Rutland Regional Medical Center charity care (Rutland, Vermont, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Rutland Regional Medical Center in Rutland, VT reported $2.8M ($2,757,597) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.6M ($2,619,994) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $138K larger than the CMS Worksheet S-10 figure (5% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,358,921 for uninsured patients (column 1) and $1,261,073 for insured patients (column 2).

The cost report also shows $3,229,309 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Rutland Regional Medical Center
- Location: Rutland, Vermont
- EIN (IRS): 03-0183483
- CCN (CMS): 470005
- Ranked index position: #459 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,757,597
- IRS 990 Sch. H line 7a (c) gross: $2,757,597
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $42,685,872
- IRS 990 total community benefit: $57,529,048 (17.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $2,619,994
- CMS S-10 line 23 col 1 (uninsured): $1,358,921
- CMS S-10 line 23 col 2 (insured): $1,261,073
- CMS S-10 line 5 (DSH / provider tax): $3,229,309
- CMS S-10 line 30 (uncompensated care): $4,701,084
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$137,603 (5% of larger)
- Total expenses (IRS 990): $338,672,122
- Total operating expenses (CMS G-3): $339,150,236
- Home-county CDC SVI (2022): 40th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/30183483/202422259349300237/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=470005)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=30183483)

## Other ranked hospitals in Vermont

- [University Of Vermont Medical Center](https://troveproject.com/hospitals/university-of-vermont-medical-center/index.md) (Burlington): IRS $12.0M, CMS $9.0M
- [Central Vermont Hospital](https://troveproject.com/hospitals/central-vermont-hospital/index.md) (Barre): IRS $1.5M, CMS $1.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '030183483';
```

Page: https://troveproject.com/hospitals/rutland-regional-medical-center/ (updated 2026-12-10). All Vermont hospitals: https://troveproject.com/hospitals/vermont/. Not medical, legal, or financial advice.
