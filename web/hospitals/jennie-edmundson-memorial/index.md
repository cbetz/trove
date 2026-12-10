# Jennie Edmundson Memorial charity care (Council Bluffs, Iowa, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Jennie Edmundson Memorial in Council Bluffs, IA reported $2.3M ($2,276,162) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.3M ($2,299,782) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $24K larger than the IRS Schedule H figure (1% of the larger figure).

On IRS Schedule H line 7a, Jennie Edmundson Memorial reported $2,307,211 in gross expense (column c) minus $31,049 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,411,267 for uninsured patients (column 1) and $888,515 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Jennie Edmundson Memorial
- Location: Council Bluffs, Iowa
- EIN (IRS): 42-0680355
- CCN (CMS): 160047
- Ranked index position: #479 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,276,162
- IRS 990 Sch. H line 7a (c) gross: $2,307,211
- IRS 990 Sch. H line 7a (d) offset: $31,049
- IRS 990 Sch. H line 7b Medicaid (net): $2,543,414
- IRS 990 total community benefit: $8,695,782 (6.7% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,299,782
- CMS S-10 line 23 col 1 (uninsured): $1,411,267
- CMS S-10 line 23 col 2 (insured): $888,515
- CMS S-10 line 30 (uncompensated care): $3,239,710
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$23,620 (1% of larger)
- Total expenses (IRS 990): $129,172,476
- Total operating expenses (CMS G-3): $128,514,475
- Home-county CDC SVI (2022): 49th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/420680355/202303179349310680/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=160047)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=420680355)

## Other ranked hospitals in Iowa

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-ia/index.md) (Cedar Rapids): IRS $21.6M, CMS $9.0M
- [Southeast Iowa Regional Medical Ctr](https://troveproject.com/hospitals/southeast-iowa-regional-medical-ctr/index.md) (West Burlington): IRS $4.6M, CMS $4.1M
- [Trinity Regional Medical Center](https://troveproject.com/hospitals/trinity-regional-medical-center/index.md) (Fort Dodge): IRS $1.0M, CMS $1.4M
- [St. Anthony Regional Hospital](https://troveproject.com/hospitals/st-anthony-regional-hospital/index.md) (Carroll): IRS $1.4M, CMS $1.1M
- [Mercyone Clinton Medical Center](https://troveproject.com/hospitals/mercyone-clinton-medical-center/index.md) (Clinton): IRS $1.0M, CMS $1.1M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '420680355';
```

Page: https://troveproject.com/hospitals/jennie-edmundson-memorial/ (updated 2026-12-10). All Iowa hospitals: https://troveproject.com/hospitals/iowa/. Not medical, legal, or financial advice.
