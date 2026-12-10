# St. Marys Regional Medical Center charity care (Lewiston, Maine, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), St. Marys Regional Medical Center in Lewiston, ME reported $1.9M ($1,939,467) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.7M ($1,734,211) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $205K larger than the CMS Worksheet S-10 figure (11% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,352,926 for uninsured patients (column 1) and $381,285 for insured patients (column 2).

The cost report also shows $4,417,818 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Marys Regional Medical Center
- Location: Lewiston, Maine
- EIN (IRS): 01-0211551
- CCN (CMS): 200034
- Ranked index position: #442 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,939,467
- IRS 990 Sch. H line 7a (c) gross: $1,939,467
- IRS 990 Sch. H line 7b Medicaid (net): $2,716,306
- IRS 990 total community benefit: $7,842,448 (2.9% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,734,211
- CMS S-10 line 23 col 1 (uninsured): $1,352,926
- CMS S-10 line 23 col 2 (insured): $381,285
- CMS S-10 line 5 (DSH / provider tax): $4,417,818
- CMS S-10 line 30 (uncompensated care): $3,538,658
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): −$205,256 (11% of larger)
- Total expenses (IRS 990): $271,412,393
- Total operating expenses (CMS G-3): $260,737,000
- Home-county CDC SVI (2022): 60th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/10211551/202313199349304406/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=200034)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=10211551)

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '010211551';
```

Page: https://troveproject.com/hospitals/st-marys-regional-medical-center/ (updated 2026-12-10). All Maine hospitals: https://troveproject.com/hospitals/maine/. Not medical, legal, or financial advice.
