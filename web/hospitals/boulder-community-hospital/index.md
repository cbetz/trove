# Boulder Community Hospital charity care (Boulder, Colorado, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Boulder Community Hospital in Boulder, CO reported $3.0M ($2,952,264) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.2M ($3,155,913) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $204K larger than the IRS Schedule H figure (6% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,640,702 for uninsured patients (column 1) and $1,515,211 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Boulder Community Hospital
- Location: Boulder, Colorado
- EIN (IRS): 84-0175870
- CCN (CMS): 060027
- Ranked index position: #444 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,952,264
- IRS 990 Sch. H line 7a (c) gross: $2,952,264
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $21,331,059
- IRS 990 total community benefit: $25,714,957 (6.1% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,155,913
- CMS S-10 line 23 col 1 (uninsured): $1,640,702
- CMS S-10 line 23 col 2 (insured): $1,515,211
- CMS S-10 line 30 (uncompensated care): $4,985,272
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$203,649 (6% of larger)
- Total expenses (IRS 990): $424,186,222
- Total operating expenses (CMS G-3): $425,230,721
- Home-county CDC SVI (2022): 21st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/840175870/202313139349302686/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=060027)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=840175870)

## Other ranked hospitals in Colorado

- [Saint Joseph Hospital](https://troveproject.com/hospitals/saint-joseph-hospital/index.md) (Denver): IRS $17.5M, CMS $15.4M
- [Southwest Memorial Hospital](https://troveproject.com/hospitals/southwest-memorial-hospital/index.md) (Cortez): IRS $3.2M, CMS $1.4M
- [Valley View Hospital](https://troveproject.com/hospitals/valley-view-hospital/index.md) (Glenwood Springs): IRS $7.3M, CMS $6.3M
- [Platte Valley Medical Center](https://troveproject.com/hospitals/platte-valley-medical-center/index.md) (Brighton): IRS $3.6M, CMS $3.1M
- [Montrose Memorial Hospital](https://troveproject.com/hospitals/montrose-memorial-hospital/index.md) (Montrose): IRS $1.9M, CMS $1.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '840175870';
```

Page: https://troveproject.com/hospitals/boulder-community-hospital/ (updated 2026-12-10). All Colorado hospitals: https://troveproject.com/hospitals/colorado/. Not medical, legal, or financial advice.
