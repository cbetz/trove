# Samaritan Lebanon Comm Hospital charity care (Lebanon, Oregon, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Samaritan Lebanon Comm Hospital in Lebanon, OR reported $1.7M ($1,653,924) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.8M ($2,751,711) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.1M larger than the IRS Schedule H figure (40% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $392,111 for uninsured patients (column 1) and $2,359,600 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Samaritan Lebanon Comm Hospital
- Location: Lebanon, Oregon
- EIN (IRS): 93-0396847
- CCN (CMS): 381323
- Ranked index position: #299 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,653,924
- IRS 990 Sch. H line 7a (c) gross: $1,653,924
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $7,495,452 (5.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,751,711
- CMS S-10 line 23 col 1 (uninsured): $392,111
- CMS S-10 line 23 col 2 (insured): $2,359,600
- CMS S-10 line 30 (uncompensated care): $3,152,771
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,097,787 (40% of larger)
- Total expenses (IRS 990): $150,774,366
- Total operating expenses (CMS G-3): $151,749,786
- Home-county CDC SVI (2022): 66th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/930396847/202313149349303311/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=381323)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=930396847)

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
WHERE ein = '930396847';
```

Page: https://troveproject.com/hospitals/samaritan-lebanon-comm-hospital/ (updated 2026-12-10). All Oregon hospitals: https://troveproject.com/hospitals/oregon/. Not medical, legal, or financial advice.
