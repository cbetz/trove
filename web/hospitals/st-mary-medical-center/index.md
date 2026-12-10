# St. Mary Medical Center charity care (Langhorne, Pennsylvania, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St. Mary Medical Center in Langhorne, PA reported $3.0M ($3,043,437) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $8.5M ($8,543,479) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $5.5M larger than the IRS Schedule H figure (64% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,509,383 for uninsured patients (column 1) and $7,034,096 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Mary Medical Center
- Location: Langhorne, Pennsylvania
- EIN (IRS): 23-1913910
- CCN (CMS): 390258
- Ranked index position: #91 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,043,437
- IRS 990 Sch. H line 7a (c) gross: $3,043,437
- IRS 990 Sch. H line 7b Medicaid (net): $10,972,453
- IRS 990 total community benefit: $31,642,211 (7.6% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $8,543,479
- CMS S-10 line 23 col 1 (uninsured): $1,509,383
- CMS S-10 line 23 col 2 (insured): $7,034,096
- CMS S-10 line 30 (uncompensated care): $11,314,697
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled with audit
- Difference (CMS − IRS): +$5,500,042 (64% of larger)
- Total expenses (IRS 990): $413,855,354
- Total operating expenses (CMS G-3): $399,076,009
- Home-county CDC SVI (2022): 13th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/231913910/202421359349309302/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=390258)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=231913910)

## Other ranked hospitals in Pennsylvania

- [Lehigh Valley](https://troveproject.com/hospitals/lehigh-valley/index.md) (Allentown): IRS $6.1M, CMS $25.7M
- [Presbyterian Medical Center](https://troveproject.com/hospitals/presbyterian-medical-center/index.md) (Philadelphia): IRS $4.6M, CMS $14.4M
- [Pennsylvania Hospital Of Uphs](https://troveproject.com/hospitals/pennsylvania-hospital-of-uphs/index.md) (Philadelphia): IRS $3.1M, CMS $11.0M
- [Robert Packer Hospital](https://troveproject.com/hospitals/robert-packer-hospital/index.md) (Sayre): IRS $10.3M, CMS $2.6M
- [The Chester County Hospital](https://troveproject.com/hospitals/the-chester-county-hospital/index.md) (West Chester): IRS $2.5M, CMS $6.6M
- [Holy Spirit Hospital](https://troveproject.com/hospitals/holy-spirit-hospital/index.md) (Camp Hill): IRS $6.5M, CMS $4.6M
- [York Hospital](https://troveproject.com/hospitals/york-hospital/index.md) (York): IRS $5.2M, CMS $7.0M
- [The Good Samaritan Hospital](https://troveproject.com/hospitals/the-good-samaritan-hospital/index.md) (Lebanon): IRS $1.4M, CMS $2.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '231913910';
```

Page: https://troveproject.com/hospitals/st-mary-medical-center/ (updated 2026-12-10). All Pennsylvania hospitals: https://troveproject.com/hospitals/pennsylvania/. Not medical, legal, or financial advice.
