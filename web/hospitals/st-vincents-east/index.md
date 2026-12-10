# St. Vincents East charity care (Birmingham, Alabama, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St. Vincents East in Birmingham, AL reported $9.0M ($8,953,534) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $17.8M ($17,757,564) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $8.8M larger than the IRS Schedule H figure (50% of the larger figure).

On IRS Schedule H line 7a, St. Vincents East reported $10,475,640 in gross expense (column c) minus $1,522,106 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $16,462,755 for uninsured patients (column 1) and $1,294,809 for insured patients (column 2).

The cost report also shows $19,834,564 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Vincents East
- Location: Birmingham, Alabama
- EIN (IRS): 63-0578923
- CCN (CMS): 010011
- Ranked index position: #49 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,953,534
- IRS 990 Sch. H line 7a (c) gross: $10,475,640
- IRS 990 Sch. H line 7a (d) offset: $1,522,106
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $12,222,245 (4.1% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $17,757,564
- CMS S-10 line 23 col 1 (uninsured): $16,462,755
- CMS S-10 line 23 col 2 (insured): $1,294,809
- CMS S-10 line 5 (DSH / provider tax): $19,834,564
- CMS S-10 line 30 (uncompensated care): $20,277,334
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$8,804,030 (50% of larger)
- Total expenses (IRS 990): $299,490,032
- Total operating expenses (CMS G-3): $299,373,547
- Home-county CDC SVI (2022): 73rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/630578923/202421369349313872/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=010011)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=630578923)

## Other ranked hospitals in Alabama

- [St Vincents Birmingham](https://troveproject.com/hospitals/st-vincents-birmingham/index.md) (Birmingham): IRS $1.9M, CMS $14.1M
- [Providence Hospital](https://troveproject.com/hospitals/providence-hospital/index.md) (Mobile): IRS $5.7M, CMS $13.6M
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
WHERE ein = '630578923';
```

Page: https://troveproject.com/hospitals/st-vincents-east/ (updated 2026-12-10). All Alabama hospitals: https://troveproject.com/hospitals/alabama/. Not medical, legal, or financial advice.
