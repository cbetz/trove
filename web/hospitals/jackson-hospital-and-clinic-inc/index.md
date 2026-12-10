# Jackson Hospital And Clinic  Inc charity care (Montgomery, Alabama, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Jackson Hospital And Clinic  Inc in Montgomery, AL reported $8.8M ($8,800,228) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $8.9M ($8,855,920) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $56K larger than the IRS Schedule H figure (1% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $8,758,955 for uninsured patients (column 1) and $96,965 for insured patients (column 2).

The cost report also shows $15,564,107 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Jackson Hospital And Clinic  Inc
- Location: Montgomery, Alabama
- EIN (IRS): 63-6001820
- CCN (CMS): 010024
- Ranked index position: #475 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,800,228
- IRS 990 Sch. H line 7a (c) gross: $8,800,228
- IRS 990 Sch. H line 7b Medicaid (net): $2,078,234
- IRS 990 total community benefit: $11,098,927 (3.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $8,855,920
- CMS S-10 line 23 col 1 (uninsured): $8,758,955
- CMS S-10 line 23 col 2 (insured): $96,965
- CMS S-10 line 5 (DSH / provider tax): $15,564,107
- CMS S-10 line 30 (uncompensated care): $11,174,863
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$55,692 (1% of larger)
- Total expenses (IRS 990): $341,340,302
- Total operating expenses (CMS G-3): $332,744,279
- Home-county CDC SVI (2022): 93rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/636001820/202333179349310208/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=010024)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=636001820)

## Other ranked hospitals in Alabama

- [St Vincents Birmingham](https://troveproject.com/hospitals/st-vincents-birmingham/index.md) (Birmingham): IRS $1.9M, CMS $14.1M
- [St. Vincents East](https://troveproject.com/hospitals/st-vincents-east/index.md) (Birmingham): IRS $9.0M, CMS $17.8M
- [Providence Hospital](https://troveproject.com/hospitals/providence-hospital/index.md) (Mobile): IRS $5.7M, CMS $13.6M
- [Russell Medical Center](https://troveproject.com/hospitals/russell-medical-center/index.md) (Alexander City): IRS $3.0M, CMS $2.2M
- [Cullman Regional](https://troveproject.com/hospitals/cullman-regional/index.md) (Cullman): IRS $1.9M, CMS $2.3M
- [Marion Regional Medical Center](https://troveproject.com/hospitals/marion-regional-medical-center/index.md) (Hamilton): IRS $1.1M, CMS $1.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '636001820';
```

Page: https://troveproject.com/hospitals/jackson-hospital-and-clinic-inc/ (updated 2026-12-10). All Alabama hospitals: https://troveproject.com/hospitals/alabama/. Not medical, legal, or financial advice.
