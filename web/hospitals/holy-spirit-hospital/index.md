# Holy Spirit Hospital charity care (Camp Hill, Pennsylvania, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Holy Spirit Hospital in Camp Hill, PA reported $6.5M ($6,515,322) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.6M ($4,591,900) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.9M larger than the CMS Worksheet S-10 figure (30% of the larger figure).

On IRS Schedule H line 7a, Holy Spirit Hospital reported $9,171,997 in gross expense (column c) minus $2,656,675 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $3,812,522 for uninsured patients (column 1) and $779,378 for insured patients (column 2).

The cost report also shows $9,963,628 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Holy Spirit Hospital
- Location: Camp Hill, Pennsylvania
- EIN (IRS): 23-1512747
- CCN (CMS): 390004
- Ranked index position: #217 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,515,322
- IRS 990 Sch. H line 7a (c) gross: $9,171,997
- IRS 990 Sch. H line 7a (d) offset: $2,656,675
- IRS 990 Sch. H line 7b Medicaid (net): $6,494,645
- IRS 990 total community benefit: $14,442,932 (4.8% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $4,591,900
- CMS S-10 line 23 col 1 (uninsured): $3,812,522
- CMS S-10 line 23 col 2 (insured): $779,378
- CMS S-10 line 5 (DSH / provider tax): $9,963,628
- CMS S-10 line 30 (uncompensated care): $7,244,233
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,923,422 (30% of larger)
- Total expenses (IRS 990): $299,403,740
- Total operating expenses (CMS G-3): $298,038,186
- Home-county CDC SVI (2022): 21st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/231512747/202401319349304640/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=390004)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=231512747)

## Other ranked hospitals in Pennsylvania

- [Lehigh Valley](https://troveproject.com/hospitals/lehigh-valley/index.md) (Allentown): IRS $6.1M, CMS $25.7M
- [Presbyterian Medical Center](https://troveproject.com/hospitals/presbyterian-medical-center/index.md) (Philadelphia): IRS $4.6M, CMS $14.4M
- [Pennsylvania Hospital Of Uphs](https://troveproject.com/hospitals/pennsylvania-hospital-of-uphs/index.md) (Philadelphia): IRS $3.1M, CMS $11.0M
- [Robert Packer Hospital](https://troveproject.com/hospitals/robert-packer-hospital/index.md) (Sayre): IRS $10.3M, CMS $2.6M
- [St. Mary Medical Center](https://troveproject.com/hospitals/st-mary-medical-center/index.md) (Langhorne): IRS $3.0M, CMS $8.5M
- [The Chester County Hospital](https://troveproject.com/hospitals/the-chester-county-hospital/index.md) (West Chester): IRS $2.5M, CMS $6.6M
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
WHERE ein = '231512747';
```

Page: https://troveproject.com/hospitals/holy-spirit-hospital/ (updated 2026-12-10). All Pennsylvania hospitals: https://troveproject.com/hospitals/pennsylvania/. Not medical, legal, or financial advice.
