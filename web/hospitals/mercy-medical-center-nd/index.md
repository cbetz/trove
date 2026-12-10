# Mercy Medical Center charity care (Williston, North Dakota, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Mercy Medical Center in Williston, ND reported $2.7M ($2,700,061) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.9M ($6,883,694) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.2M larger than the IRS Schedule H figure (61% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,255,743 for uninsured patients (column 1) and $627,951 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Mercy Medical Center
- Location: Williston, North Dakota
- EIN (IRS): 45-0231183
- CCN (CMS): 351334
- Ranked index position: #127 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,700,061
- IRS 990 Sch. H line 7a (c) gross: $2,700,061
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $1,318,890
- IRS 990 total community benefit: $4,507,972 (4.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $6,883,694
- CMS S-10 line 23 col 1 (uninsured): $6,255,743
- CMS S-10 line 23 col 2 (insured): $627,951
- CMS S-10 line 30 (uncompensated care): $11,056,576
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$4,183,633 (61% of larger)
- Total expenses (IRS 990): $95,321,201
- Total operating expenses (CMS G-3): $97,273,132
- Home-county CDC SVI (2022): 51st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/450231183/202411309349302861/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=351334)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=450231183)

## Other ranked hospitals in North Dakota

- [St Josephs Hospital & Health Ctr](https://troveproject.com/hospitals/st-josephs-hospital-health-ctr/index.md) (Dickinson): IRS $1.5M, CMS $4.1M
- [Altru Health System-Altru Hospital](https://troveproject.com/hospitals/altru-health-system-altru-hospital/index.md) (Grand Forks): IRS $2.6M, CMS $2.0M
- [Innovis Health](https://troveproject.com/hospitals/innovis-health/index.md) (Fargo): IRS $3.0M, CMS $3.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '450231183';
```

Page: https://troveproject.com/hospitals/mercy-medical-center-nd/ (updated 2026-12-10). All North Dakota hospitals: https://troveproject.com/hospitals/north-dakota/. Not medical, legal, or financial advice.
