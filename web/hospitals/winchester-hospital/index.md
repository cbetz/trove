# Winchester Hospital charity care (Winchester, Massachusetts, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Winchester Hospital in Winchester, MA reported $3.2M ($3,185,464) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.6M ($2,551,715) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $634K larger than the CMS Worksheet S-10 figure (20% of the larger figure).

On IRS Schedule H line 7a, Winchester Hospital reported $4,220,118 in gross expense (column c) minus $1,034,654 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $2,031,438 for uninsured patients (column 1) and $520,277 for insured patients (column 2).

The cost report also shows $5,329,693 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Winchester Hospital
- Location: Winchester, Massachusetts
- EIN (IRS): 04-2104434
- CCN (CMS): 220105
- Ranked index position: #362 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,185,464
- IRS 990 Sch. H line 7a (c) gross: $4,220,118
- IRS 990 Sch. H line 7a (d) offset: $1,034,654
- IRS 990 Sch. H line 7b Medicaid (net): $1,556,175
- IRS 990 total community benefit: $24,338,137 (7.1% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $2,551,715
- CMS S-10 line 23 col 1 (uninsured): $2,031,438
- CMS S-10 line 23 col 2 (insured): $520,277
- CMS S-10 line 5 (DSH / provider tax): $5,329,693
- CMS S-10 line 30 (uncompensated care): $5,756,895
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$633,749 (20% of larger)
- Total expenses (IRS 990): $343,339,597
- Total operating expenses (CMS G-3): $343,793,047
- Home-county CDC SVI (2022): 29th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/42104434/202422279349302772/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=220105)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=42104434)

## Other ranked hospitals in Massachusetts

- [Boston Medical Center](https://troveproject.com/hospitals/boston-medical-center/index.md) (Boston): IRS $99.5M, CMS $111.5M
- [Beth Israel Deaconess Medical Center](https://troveproject.com/hospitals/beth-israel-deaconess-medical-center/index.md) (Boston): IRS $23.8M, CMS $12.4M
- [Baystate Medical Center](https://troveproject.com/hospitals/baystate-medical-center/index.md) (Springfield): IRS $7.3M, CMS $3.9M
- [Mount Auburn Hospital](https://troveproject.com/hospitals/mount-auburn-hospital/index.md) (Cambridge): IRS $5.6M, CMS $2.2M
- [Lahey Clinic Hospital  Inc.](https://troveproject.com/hospitals/lahey-clinic-hospital-inc/index.md) (Burlington): IRS $7.2M, CMS $9.3M
- [Southcoast Hospitals Group  Inc](https://troveproject.com/hospitals/southcoast-hospitals-group-inc/index.md) (Fall River): IRS $6.5M, CMS $8.2M
- [Beverly Hospital](https://troveproject.com/hospitals/beverly-hospital/index.md) (Beverly): IRS $2.6M, CMS $1.5M
- [Lowell General Hospital](https://troveproject.com/hospitals/lowell-general-hospital/index.md) (Lowell): IRS $3.1M, CMS $2.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '042104434';
```

Page: https://troveproject.com/hospitals/winchester-hospital/ (updated 2026-12-10). All Massachusetts hospitals: https://troveproject.com/hospitals/massachusetts/. Not medical, legal, or financial advice.
