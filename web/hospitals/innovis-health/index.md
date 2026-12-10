# Innovis Health charity care (Fargo, North Dakota, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Innovis Health in Fargo, ND reported $3.0M ($3,047,644) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.0M ($3,026,744) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $21K larger than the CMS Worksheet S-10 figure (1% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,908,328 for uninsured patients (column 1) and $118,416 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Innovis Health
- Location: Fargo, North Dakota
- EIN (IRS): 26-1175213
- CCN (CMS): 350070
- Ranked index position: #481 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,047,644
- IRS 990 Sch. H line 7a (c) gross: $3,047,644
- IRS 990 Sch. H line 7b Medicaid (net): $18,172,906
- IRS 990 total community benefit: $22,842,222 (3.9% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $3,026,744
- CMS S-10 line 23 col 1 (uninsured): $2,908,328
- CMS S-10 line 23 col 2 (insured): $118,416
- CMS S-10 line 30 (uncompensated care): $7,891,485
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$20,900 (1% of larger)
- Total expenses (IRS 990): $589,895,217
- Total operating expenses (CMS G-3): $566,172,530
- Home-county CDC SVI (2022): 25th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/261175213/202431249349300218/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=350070)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=261175213)

## Other ranked hospitals in North Dakota

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-nd/index.md) (Williston): IRS $2.7M, CMS $6.9M
- [St Josephs Hospital & Health Ctr](https://troveproject.com/hospitals/st-josephs-hospital-health-ctr/index.md) (Dickinson): IRS $1.5M, CMS $4.1M
- [Altru Health System-Altru Hospital](https://troveproject.com/hospitals/altru-health-system-altru-hospital/index.md) (Grand Forks): IRS $2.6M, CMS $2.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '261175213';
```

Page: https://troveproject.com/hospitals/innovis-health/ (updated 2026-12-10). All North Dakota hospitals: https://troveproject.com/hospitals/north-dakota/. Not medical, legal, or financial advice.
