# Russell Medical Center charity care (Alexander City, Alabama, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Russell Medical Center in Alexander City, AL reported $3.0M ($3,049,342) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.2M ($2,230,652) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $819K larger than the CMS Worksheet S-10 figure (27% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,757,470 for uninsured patients (column 1) and $473,182 for insured patients (column 2).

The cost report also shows $6,258,661 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Russell Medical Center
- Location: Alexander City, Alabama
- EIN (IRS): 63-0385130
- CCN (CMS): 010065
- Ranked index position: #334 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,049,342
- IRS 990 Sch. H line 7a (c) gross: $3,049,342
- IRS 990 total community benefit: $3,131,338 (3.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,230,652
- CMS S-10 line 23 col 1 (uninsured): $1,757,470
- CMS S-10 line 23 col 2 (insured): $473,182
- CMS S-10 line 5 (DSH / provider tax): $6,258,661
- CMS S-10 line 30 (uncompensated care): $3,874,218
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$818,690 (27% of larger)
- Total expenses (IRS 990): $86,363,445
- Total operating expenses (CMS G-3): $86,399,141
- Home-county CDC SVI (2022): 87th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/630385130/202333179349300113/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=010065)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=630385130)

## Other ranked hospitals in Alabama

- [St Vincents Birmingham](https://troveproject.com/hospitals/st-vincents-birmingham/index.md) (Birmingham): IRS $1.9M, CMS $14.1M
- [St. Vincents East](https://troveproject.com/hospitals/st-vincents-east/index.md) (Birmingham): IRS $9.0M, CMS $17.8M
- [Providence Hospital](https://troveproject.com/hospitals/providence-hospital/index.md) (Mobile): IRS $5.7M, CMS $13.6M
- [Cullman Regional](https://troveproject.com/hospitals/cullman-regional/index.md) (Cullman): IRS $1.9M, CMS $2.3M
- [Marion Regional Medical Center](https://troveproject.com/hospitals/marion-regional-medical-center/index.md) (Hamilton): IRS $1.1M, CMS $1.3M
- [Jackson Hospital And Clinic  Inc](https://troveproject.com/hospitals/jackson-hospital-and-clinic-inc/index.md) (Montgomery): IRS $8.8M, CMS $8.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '630385130';
```

Page: https://troveproject.com/hospitals/russell-medical-center/ (updated 2026-12-10). All Alabama hospitals: https://troveproject.com/hospitals/alabama/. Not medical, legal, or financial advice.
