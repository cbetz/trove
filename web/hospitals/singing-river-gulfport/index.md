# Singing River Gulfport charity care (Gulfport, Mississippi, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Singing River Gulfport in Gulfport, MS reported $1.6M ($1,632,207) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.2M ($1,211,767) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $420K larger than the CMS Worksheet S-10 figure (26% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,021,171 for uninsured patients (column 1) and $190,596 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Singing River Gulfport
- Location: Gulfport, Mississippi
- EIN (IRS): 85-1538878
- CCN (CMS): 250123
- Ranked index position: #393 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,632,207
- IRS 990 Sch. H line 7a (c) gross: $1,632,207
- IRS 990 total community benefit: $2,726,642 (2.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,211,767
- CMS S-10 line 23 col 1 (uninsured): $1,021,171
- CMS S-10 line 23 col 2 (insured): $190,596
- CMS S-10 line 30 (uncompensated care): $7,444,929
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$420,440 (26% of larger)
- Total expenses (IRS 990): $112,547,061
- Total operating expenses (CMS G-3): $112,572,376
- Home-county CDC SVI (2022): 92nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/851538878/202442279349302289/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=250123)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=851538878)

## Other ranked hospitals in Mississippi

- [North Mississippi Medical Center](https://troveproject.com/hospitals/north-mississippi-medical-center/index.md) (Tupelo): IRS $32.5M, CMS $27.0M
- [Baptist Mem Hospital Desoto](https://troveproject.com/hospitals/baptist-mem-hospital-desoto/index.md) (Southaven): IRS $14.0M, CMS $18.4M
- [Baptist Mem Hospital Union County](https://troveproject.com/hospitals/baptist-mem-hospital-union-county/index.md) (New Albany): IRS $7.1M, CMS $5.4M
- [Baptist Mem Hospital North Miss](https://troveproject.com/hospitals/baptist-mem-hospital-north-miss/index.md) (Oxford): IRS $9.5M, CMS $10.3M
- [Pontotoc Health Services](https://troveproject.com/hospitals/pontotoc-health-services/index.md) (Pontotoc): IRS $1.9M, CMS $2.2M
- [Ms Baptist Medical Center](https://troveproject.com/hospitals/ms-baptist-medical-center/index.md) (Jackson): IRS $12.6M, CMS $13.0M
- [Monroe Health Services  Inc.](https://troveproject.com/hospitals/monroe-health-services-inc/index.md) (Amory): IRS $2.0M, CMS $2.2M
- [Baptist Medical Center - Yazoo](https://troveproject.com/hospitals/baptist-medical-center-yazoo/index.md) (Yazoo City): IRS $1.6M, CMS $1.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '851538878';
```

Page: https://troveproject.com/hospitals/singing-river-gulfport/ (updated 2026-12-10). All Mississippi hospitals: https://troveproject.com/hospitals/mississippi/. Not medical, legal, or financial advice.
