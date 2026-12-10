# Providence Hospital charity care (Mobile, Alabama, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Providence Hospital in Mobile, AL reported $5.7M ($5,743,113) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $13.6M ($13,612,731) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $7.9M larger than the IRS Schedule H figure (58% of the larger figure).

On IRS Schedule H line 7a, Providence Hospital reported $7,813,734 in gross expense (column c) minus $2,070,621 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $11,571,862 for uninsured patients (column 1) and $2,040,869 for insured patients (column 2).

The cost report also shows $18,156,855 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Providence Hospital
- Location: Mobile, Alabama
- EIN (IRS): 63-0288861
- CCN (CMS): 010090
- Ranked index position: #58 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,743,113
- IRS 990 Sch. H line 7a (c) gross: $7,813,734
- IRS 990 Sch. H line 7a (d) offset: $2,070,621
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $6,394,627 (2.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $13,612,731
- CMS S-10 line 23 col 1 (uninsured): $11,571,862
- CMS S-10 line 23 col 2 (insured): $2,040,869
- CMS S-10 line 5 (DSH / provider tax): $18,156,855
- CMS S-10 line 30 (uncompensated care): $17,364,283
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$7,869,618 (58% of larger)
- Total expenses (IRS 990): $262,989,010
- Total operating expenses (CMS G-3): $259,278,978
- Home-county CDC SVI (2022): 83rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/630288861/202421349349308852/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=010090)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=630288861)

## Other ranked hospitals in Alabama

- [St Vincents Birmingham](https://troveproject.com/hospitals/st-vincents-birmingham/index.md) (Birmingham): IRS $1.9M, CMS $14.1M
- [St. Vincents East](https://troveproject.com/hospitals/st-vincents-east/index.md) (Birmingham): IRS $9.0M, CMS $17.8M
- [Russell Medical Center](https://troveproject.com/hospitals/russell-medical-center/index.md) (Alexander City): IRS $3.0M, CMS $2.2M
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
WHERE ein = '630288861';
```

Page: https://troveproject.com/hospitals/providence-hospital/ (updated 2026-12-10). All Alabama hospitals: https://troveproject.com/hospitals/alabama/. Not medical, legal, or financial advice.
