# Monroe Health Services  Inc. charity care (Amory, Mississippi, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Monroe Health Services  Inc. in Amory, MS reported $2.0M ($2,042,054) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.2M ($2,216,929) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $175K larger than the IRS Schedule H figure (8% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,133,723 for uninsured patients (column 1) and $83,206 for insured patients (column 2).

The cost report also shows $5,459,705 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Monroe Health Services  Inc.
- Location: Amory, Mississippi
- EIN (IRS): 32-0583236
- CCN (CMS): 250025
- Ranked index position: #455 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,042,054
- IRS 990 Sch. H line 7a (c) gross: $2,042,054
- IRS 990 total community benefit: $2,042,054 (4.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $2,216,929
- CMS S-10 line 23 col 1 (uninsured): $2,133,723
- CMS S-10 line 23 col 2 (insured): $83,206
- CMS S-10 line 5 (DSH / provider tax): $5,459,705
- CMS S-10 line 30 (uncompensated care): $3,805,842
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$174,875 (8% of larger)
- Total expenses (IRS 990): $44,589,787
- Total operating expenses (CMS G-3): $44,589,789
- Home-county CDC SVI (2022): 62nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/320583236/202412289349301686/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=250025)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=320583236)

## Other ranked hospitals in Mississippi

- [North Mississippi Medical Center](https://troveproject.com/hospitals/north-mississippi-medical-center/index.md) (Tupelo): IRS $32.5M, CMS $27.0M
- [Baptist Mem Hospital Desoto](https://troveproject.com/hospitals/baptist-mem-hospital-desoto/index.md) (Southaven): IRS $14.0M, CMS $18.4M
- [Baptist Mem Hospital Union County](https://troveproject.com/hospitals/baptist-mem-hospital-union-county/index.md) (New Albany): IRS $7.1M, CMS $5.4M
- [Baptist Mem Hospital North Miss](https://troveproject.com/hospitals/baptist-mem-hospital-north-miss/index.md) (Oxford): IRS $9.5M, CMS $10.3M
- [Singing River Gulfport](https://troveproject.com/hospitals/singing-river-gulfport/index.md) (Gulfport): IRS $1.6M, CMS $1.2M
- [Pontotoc Health Services](https://troveproject.com/hospitals/pontotoc-health-services/index.md) (Pontotoc): IRS $1.9M, CMS $2.2M
- [Ms Baptist Medical Center](https://troveproject.com/hospitals/ms-baptist-medical-center/index.md) (Jackson): IRS $12.6M, CMS $13.0M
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
WHERE ein = '320583236';
```

Page: https://troveproject.com/hospitals/monroe-health-services-inc/ (updated 2026-12-10). All Mississippi hospitals: https://troveproject.com/hospitals/mississippi/. Not medical, legal, or financial advice.
