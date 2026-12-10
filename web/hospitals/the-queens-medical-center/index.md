# The Queens Medical Center charity care (Honolulu, Hawaii, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), The Queens Medical Center in Honolulu, HI reported $2.1M ($2,067,428) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.4M ($3,392,922) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.3M larger than the IRS Schedule H figure (39% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $3,280,410 for uninsured patients (column 1) and $112,512 for insured patients (column 2).

The cost report also shows $64,768,645 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: The Queens Medical Center
- Location: Honolulu, Hawaii
- EIN (IRS): 99-0073524
- CCN (CMS): 120001
- Ranked index position: #273 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,067,428
- IRS 990 Sch. H line 7a (c) gross: $2,067,428
- IRS 990 Sch. H line 7b Medicaid (net): $54,878,000
- IRS 990 total community benefit: $105,993,261 (7.5% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $3,392,922
- CMS S-10 line 23 col 1 (uninsured): $3,280,410
- CMS S-10 line 23 col 2 (insured): $112,512
- CMS S-10 line 5 (DSH / provider tax): $64,768,645
- CMS S-10 line 30 (uncompensated care): $5,351,899
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$1,325,494 (39% of larger)
- Total expenses (IRS 990): $1,418,990,527
- Total operating expenses (CMS G-3): $1,411,120,455
- Home-county CDC SVI (2022): 57th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/990073524/202401309349305315/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=120001)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=990073524)

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '990073524';
```

Page: https://troveproject.com/hospitals/the-queens-medical-center/ (updated 2026-12-10). All Hawaii hospitals: https://troveproject.com/hospitals/hawaii/. Not medical, legal, or financial advice.
