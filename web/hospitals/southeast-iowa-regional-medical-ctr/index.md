# Southeast Iowa Regional Medical Ctr charity care (West Burlington, Iowa, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Southeast Iowa Regional Medical Ctr in West Burlington, IA reported $4.6M ($4,581,205) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.1M ($4,096,095) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $485K larger than the CMS Worksheet S-10 figure (11% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $712,538 for uninsured patients (column 1) and $3,383,557 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Southeast Iowa Regional Medical Ctr
- Location: West Burlington, Iowa
- EIN (IRS): 42-0680407
- CCN (CMS): 160057
- Ranked index position: #383 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,581,205
- IRS 990 Sch. H line 7a (c) gross: $4,581,205
- IRS 990 Sch. H line 7b Medicaid (net): $21,094,004
- IRS 990 total community benefit: $30,537,052 (8.0% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $4,096,095
- CMS S-10 line 23 col 1 (uninsured): $712,538
- CMS S-10 line 23 col 2 (insured): $3,383,557
- CMS S-10 line 30 (uncompensated care): $7,862,284
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$485,110 (11% of larger)
- Total expenses (IRS 990): $380,420,311
- Total operating expenses (CMS G-3): $375,275,235
- Home-county CDC SVI (2022): 42nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/420680407/202431329349300128/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=160057)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=420680407)

## Other ranked hospitals in Iowa

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-ia/index.md) (Cedar Rapids): IRS $21.6M, CMS $9.0M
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
WHERE ein = '420680407';
```

Page: https://troveproject.com/hospitals/southeast-iowa-regional-medical-ctr/ (updated 2026-12-10). All Iowa hospitals: https://troveproject.com/hospitals/iowa/. Not medical, legal, or financial advice.
