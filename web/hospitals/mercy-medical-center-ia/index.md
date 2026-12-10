# Mercy Medical Center charity care (Cedar Rapids, Iowa, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Mercy Medical Center in Cedar Rapids, IA reported $21.6M ($21,603,918) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $9.0M ($9,031,570) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $12.6M larger than the CMS Worksheet S-10 figure (58% of the larger figure).

On IRS Schedule H line 7a, Mercy Medical Center reported $69,422,492 in gross expense (column c) minus $47,818,574 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $2,606,916 for uninsured patients (column 1) and $6,424,654 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Mercy Medical Center
- Location: Cedar Rapids, Iowa
- EIN (IRS): 42-0698295
- CCN (CMS): 160079
- Ranked index position: #27 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $21,603,918
- IRS 990 Sch. H line 7a (c) gross: $69,422,492
- IRS 990 Sch. H line 7a (d) offset: $47,818,574
- IRS 990 Sch. H line 7b Medicaid (net): $16,184,467
- IRS 990 total community benefit: $38,203,783 (8.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $9,031,570
- CMS S-10 line 23 col 1 (uninsured): $2,606,916
- CMS S-10 line 23 col 2 (insured): $6,424,654
- CMS S-10 line 30 (uncompensated care): $10,326,396
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$12,572,348 (58% of larger)
- Total expenses (IRS 990): $456,035,429
- Total operating expenses (CMS G-3): $452,456,000
- Home-county CDC SVI (2022): 19th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/420698295/202421369349313372/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=160079)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=420698295)

## Other ranked hospitals in Iowa

- [Southeast Iowa Regional Medical Ctr](https://troveproject.com/hospitals/southeast-iowa-regional-medical-ctr/index.md) (West Burlington): IRS $4.6M, CMS $4.1M
- [Trinity Regional Medical Center](https://troveproject.com/hospitals/trinity-regional-medical-center/index.md) (Fort Dodge): IRS $1.0M, CMS $1.4M
- [St. Anthony Regional Hospital](https://troveproject.com/hospitals/st-anthony-regional-hospital/index.md) (Carroll): IRS $1.4M, CMS $1.1M
- [Mercyone Clinton Medical Center](https://troveproject.com/hospitals/mercyone-clinton-medical-center/index.md) (Clinton): IRS $1.0M, CMS $1.1M
- [Jennie Edmundson Memorial](https://troveproject.com/hospitals/jennie-edmundson-memorial/index.md) (Council Bluffs): IRS $2.3M, CMS $2.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '420698295';
```

Page: https://troveproject.com/hospitals/mercy-medical-center-ia/ (updated 2026-12-10). All Iowa hospitals: https://troveproject.com/hospitals/iowa/. Not medical, legal, or financial advice.
