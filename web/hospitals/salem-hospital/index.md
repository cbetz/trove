# Salem Hospital charity care (Salem, Oregon, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Salem Hospital in Salem, OR reported $17.8M ($17,764,423) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $21.0M ($20,988,517) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $3.2M larger than the IRS Schedule H figure (15% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $11,483,249 for uninsured patients (column 1) and $9,505,268 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Salem Hospital
- Location: Salem, Oregon
- EIN (IRS): 93-0579722
- CCN (CMS): 380051
- Ranked index position: #151 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $17,764,423
- IRS 990 Sch. H line 7a (c) gross: $17,764,423
- IRS 990 Sch. H line 7b Medicaid (net): $66,807,930
- IRS 990 total community benefit: $117,634,833 (10.9% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $20,988,517
- CMS S-10 line 23 col 1 (uninsured): $11,483,249
- CMS S-10 line 23 col 2 (insured): $9,505,268
- CMS S-10 line 30 (uncompensated care): $21,907,326
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$3,224,094 (15% of larger)
- Total expenses (IRS 990): $1,082,732,829
- Total operating expenses (CMS G-3): $1,063,459,577
- Home-county CDC SVI (2022): 90th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/930579722/202421309349303272/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=380051)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=930579722)

## Other ranked hospitals in Oregon

- [Adventist Medical Center-Portland](https://troveproject.com/hospitals/adventist-medical-center-portland/index.md) (Portland): IRS $2.9M, CMS $6.1M
- [Salem Health West Valley](https://troveproject.com/hospitals/salem-health-west-valley/index.md) (Dallas): IRS $4.8M, CMS $2.3M
- [Legacy Emanuel Hospital & Health Ctr](https://troveproject.com/hospitals/legacy-emanuel-hospital-health-ctr/index.md) (Portland): IRS $19.1M, CMS $17.0M
- [Legacy Meridian Park Hospital](https://troveproject.com/hospitals/legacy-meridian-park-hospital/index.md) (Tualatin): IRS $3.5M, CMS $5.3M
- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-or/index.md) (Roseburg): IRS $1.2M, CMS $3.0M
- [Samaritan Pacific Comm Hospital](https://troveproject.com/hospitals/samaritan-pacific-comm-hospital/index.md) (Newport): IRS $1.9M, CMS $3.2M
- [Legacy Mount Hood Medical Center](https://troveproject.com/hospitals/legacy-mount-hood-medical-center/index.md) (Gresham): IRS $5.6M, CMS $6.8M
- [Legacy Good Samaritan Hospital](https://troveproject.com/hospitals/legacy-good-samaritan-hospital/index.md) (Portland): IRS $5.6M, CMS $6.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '930579722';
```

Page: https://troveproject.com/hospitals/salem-hospital/ (updated 2026-12-10). All Oregon hospitals: https://troveproject.com/hospitals/oregon/. Not medical, legal, or financial advice.
