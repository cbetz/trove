# Good Shepherd Medical Center charity care (Hermiston, Oregon, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Good Shepherd Medical Center in Hermiston, OR reported $4.3M ($4,268,935) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.2M ($5,182,502) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $914K larger than the IRS Schedule H figure (18% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $5,114,913 for uninsured patients (column 1) and $67,589 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Good Shepherd Medical Center
- Location: Hermiston, Oregon
- EIN (IRS): 93-0425580
- CCN (CMS): 381325
- Ranked index position: #318 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,268,935
- IRS 990 Sch. H line 7a (c) gross: $4,268,935
- IRS 990 Sch. H line 7b Medicaid (net): $4,911,955
- IRS 990 total community benefit: $45,016,768 (26.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $5,182,502
- CMS S-10 line 23 col 1 (uninsured): $5,114,913
- CMS S-10 line 23 col 2 (insured): $67,589
- CMS S-10 line 30 (uncompensated care): $6,815,660
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$913,567 (18% of larger)
- Total expenses (IRS 990): $168,697,863
- Total operating expenses (CMS G-3): $168,059,373
- Home-county CDC SVI (2022): 93rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/930425580/202411249349302316/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=381325)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=930425580)

## Other ranked hospitals in Oregon

- [Salem Hospital](https://troveproject.com/hospitals/salem-hospital/index.md) (Salem): IRS $17.8M, CMS $21.0M
- [Adventist Medical Center-Portland](https://troveproject.com/hospitals/adventist-medical-center-portland/index.md) (Portland): IRS $2.9M, CMS $6.1M
- [Salem Health West Valley](https://troveproject.com/hospitals/salem-health-west-valley/index.md) (Dallas): IRS $4.8M, CMS $2.3M
- [Legacy Emanuel Hospital & Health Ctr](https://troveproject.com/hospitals/legacy-emanuel-hospital-health-ctr/index.md) (Portland): IRS $19.1M, CMS $17.0M
- [Legacy Meridian Park Hospital](https://troveproject.com/hospitals/legacy-meridian-park-hospital/index.md) (Tualatin): IRS $3.5M, CMS $5.3M
- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-or/index.md) (Roseburg): IRS $1.2M, CMS $3.0M
- [Samaritan Pacific Comm Hospital](https://troveproject.com/hospitals/samaritan-pacific-comm-hospital/index.md) (Newport): IRS $1.9M, CMS $3.2M
- [Legacy Mount Hood Medical Center](https://troveproject.com/hospitals/legacy-mount-hood-medical-center/index.md) (Gresham): IRS $5.6M, CMS $6.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '930425580';
```

Page: https://troveproject.com/hospitals/good-shepherd-medical-center-or/ (updated 2026-12-10). All Oregon hospitals: https://troveproject.com/hospitals/oregon/. Not medical, legal, or financial advice.
