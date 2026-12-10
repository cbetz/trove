# Beth Israel Deaconess Medical Center charity care (Boston, Massachusetts, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Beth Israel Deaconess Medical Center in Boston, MA reported $23.8M ($23,848,613) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $12.4M ($12,385,414) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $11.5M larger than the CMS Worksheet S-10 figure (48% of the larger figure).

On IRS Schedule H line 7a, Beth Israel Deaconess Medical Center reported $32,363,529 in gross expense (column c) minus $8,514,916 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $11,538,454 for uninsured patients (column 1) and $846,960 for insured patients (column 2).

The cost report also shows $10,102,990 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Beth Israel Deaconess Medical Center
- Location: Boston, Massachusetts
- EIN (IRS): 04-2103881
- CCN (CMS): 220086
- Ranked index position: #31 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $23,848,613
- IRS 990 Sch. H line 7a (c) gross: $32,363,529
- IRS 990 Sch. H line 7a (d) offset: $8,514,916
- IRS 990 Sch. H line 7b Medicaid (net): $19,329,502
- IRS 990 total community benefit: $265,854,608 (10.3% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $12,385,414
- CMS S-10 line 23 col 1 (uninsured): $11,538,454
- CMS S-10 line 23 col 2 (insured): $846,960
- CMS S-10 line 5 (DSH / provider tax): $10,102,990
- CMS S-10 line 30 (uncompensated care): $25,103,139
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$11,463,199 (48% of larger)
- Total expenses (IRS 990): $2,574,202,267
- Total operating expenses (CMS G-3): $2,574,253,470
- Home-county CDC SVI (2022): 78th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/42103881/202402279349302810/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=220086)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=42103881)

## Other ranked hospitals in Massachusetts

- [Boston Medical Center](https://troveproject.com/hospitals/boston-medical-center/index.md) (Boston): IRS $99.5M, CMS $111.5M
- [Baystate Medical Center](https://troveproject.com/hospitals/baystate-medical-center/index.md) (Springfield): IRS $7.3M, CMS $3.9M
- [Mount Auburn Hospital](https://troveproject.com/hospitals/mount-auburn-hospital/index.md) (Cambridge): IRS $5.6M, CMS $2.2M
- [Lahey Clinic Hospital  Inc.](https://troveproject.com/hospitals/lahey-clinic-hospital-inc/index.md) (Burlington): IRS $7.2M, CMS $9.3M
- [Southcoast Hospitals Group  Inc](https://troveproject.com/hospitals/southcoast-hospitals-group-inc/index.md) (Fall River): IRS $6.5M, CMS $8.2M
- [Beverly Hospital](https://troveproject.com/hospitals/beverly-hospital/index.md) (Beverly): IRS $2.6M, CMS $1.5M
- [Lowell General Hospital](https://troveproject.com/hospitals/lowell-general-hospital/index.md) (Lowell): IRS $3.1M, CMS $2.0M
- [Emerson Hospital](https://troveproject.com/hospitals/emerson-hospital/index.md) (Concord): IRS $3.6M, CMS $2.6M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '042103881';
```

Page: https://troveproject.com/hospitals/beth-israel-deaconess-medical-center/ (updated 2026-12-10). All Massachusetts hospitals: https://troveproject.com/hospitals/massachusetts/. Not medical, legal, or financial advice.
