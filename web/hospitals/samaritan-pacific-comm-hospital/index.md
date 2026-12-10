# Samaritan Pacific Comm Hospital charity care (Newport, Oregon, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Samaritan Pacific Comm Hospital in Newport, OR reported $1.9M ($1,948,439) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.2M ($3,215,057) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.3M larger than the IRS Schedule H figure (39% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $607,911 for uninsured patients (column 1) and $2,607,146 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Samaritan Pacific Comm Hospital
- Location: Newport, Oregon
- EIN (IRS): 93-1329784
- CCN (CMS): 381314
- Ranked index position: #278 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,948,439
- IRS 990 Sch. H line 7a (c) gross: $1,948,439
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $6,672,988 (5.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,215,057
- CMS S-10 line 23 col 1 (uninsured): $607,911
- CMS S-10 line 23 col 2 (insured): $2,607,146
- CMS S-10 line 30 (uncompensated care): $3,803,987
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,266,618 (39% of larger)
- Total expenses (IRS 990): $134,438,954
- Total operating expenses (CMS G-3): $136,365,526
- Home-county CDC SVI (2022): 72nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/931329784/202343149349303024/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=381314)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=931329784)

## Other ranked hospitals in Oregon

- [Salem Hospital](https://troveproject.com/hospitals/salem-hospital/index.md) (Salem): IRS $17.8M, CMS $21.0M
- [Adventist Medical Center-Portland](https://troveproject.com/hospitals/adventist-medical-center-portland/index.md) (Portland): IRS $2.9M, CMS $6.1M
- [Salem Health West Valley](https://troveproject.com/hospitals/salem-health-west-valley/index.md) (Dallas): IRS $4.8M, CMS $2.3M
- [Legacy Emanuel Hospital & Health Ctr](https://troveproject.com/hospitals/legacy-emanuel-hospital-health-ctr/index.md) (Portland): IRS $19.1M, CMS $17.0M
- [Legacy Meridian Park Hospital](https://troveproject.com/hospitals/legacy-meridian-park-hospital/index.md) (Tualatin): IRS $3.5M, CMS $5.3M
- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-or/index.md) (Roseburg): IRS $1.2M, CMS $3.0M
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
WHERE ein = '931329784';
```

Page: https://troveproject.com/hospitals/samaritan-pacific-comm-hospital/ (updated 2026-12-10). All Oregon hospitals: https://troveproject.com/hospitals/oregon/. Not medical, legal, or financial advice.
