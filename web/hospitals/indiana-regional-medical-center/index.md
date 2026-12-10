# Indiana Regional Medical Center charity care (Indiana, Pennsylvania, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Indiana Regional Medical Center in Indiana, PA reported $1.8M ($1,844,212) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.8M ($1,843,136) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1K larger than the CMS Worksheet S-10 figure (0% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $948,314 for uninsured patients (column 1) and $894,822 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Indiana Regional Medical Center
- Location: Indiana, Pennsylvania
- EIN (IRS): 25-0965404
- CCN (CMS): 390173
- Ranked index position: #486 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,844,212
- IRS 990 Sch. H line 7a (c) gross: $1,844,212
- IRS 990 Sch. H line 7b Medicaid (net): $6,986,878
- IRS 990 total community benefit: $25,857,736 (12.8% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,843,136
- CMS S-10 line 23 col 1 (uninsured): $948,314
- CMS S-10 line 23 col 2 (insured): $894,822
- CMS S-10 line 30 (uncompensated care): $4,137,944
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,076 (0% of larger)
- Total expenses (IRS 990): $202,771,331
- Total operating expenses (CMS G-3): $195,731,369
- Home-county CDC SVI (2022): 45th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/250965404/202411349349307656/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=390173)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=250965404)

## Other ranked hospitals in Pennsylvania

- [Lehigh Valley](https://troveproject.com/hospitals/lehigh-valley/index.md) (Allentown): IRS $6.1M, CMS $25.7M
- [Presbyterian Medical Center](https://troveproject.com/hospitals/presbyterian-medical-center/index.md) (Philadelphia): IRS $4.6M, CMS $14.4M
- [Pennsylvania Hospital Of Uphs](https://troveproject.com/hospitals/pennsylvania-hospital-of-uphs/index.md) (Philadelphia): IRS $3.1M, CMS $11.0M
- [Robert Packer Hospital](https://troveproject.com/hospitals/robert-packer-hospital/index.md) (Sayre): IRS $10.3M, CMS $2.6M
- [St. Mary Medical Center](https://troveproject.com/hospitals/st-mary-medical-center/index.md) (Langhorne): IRS $3.0M, CMS $8.5M
- [The Chester County Hospital](https://troveproject.com/hospitals/the-chester-county-hospital/index.md) (West Chester): IRS $2.5M, CMS $6.6M
- [Holy Spirit Hospital](https://troveproject.com/hospitals/holy-spirit-hospital/index.md) (Camp Hill): IRS $6.5M, CMS $4.6M
- [York Hospital](https://troveproject.com/hospitals/york-hospital/index.md) (York): IRS $5.2M, CMS $7.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '250965404';
```

Page: https://troveproject.com/hospitals/indiana-regional-medical-center/ (updated 2026-12-10). All Pennsylvania hospitals: https://troveproject.com/hospitals/pennsylvania/. Not medical, legal, or financial advice.
