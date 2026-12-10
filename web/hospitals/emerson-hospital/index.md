# Emerson Hospital charity care (Concord, Massachusetts, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Emerson Hospital in Concord, MA reported $3.6M ($3,623,855) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.6M ($2,571,967) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.1M larger than the CMS Worksheet S-10 figure (29% of the larger figure).

On IRS Schedule H line 7a, Emerson Hospital reported $4,236,877 in gross expense (column c) minus $613,022 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,286,710 for uninsured patients (column 1) and $1,285,257 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Emerson Hospital
- Location: Concord, Massachusetts
- EIN (IRS): 04-2103565
- CCN (CMS): 220084
- Ranked index position: #303 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,623,855
- IRS 990 Sch. H line 7a (c) gross: $4,236,877
- IRS 990 Sch. H line 7a (d) offset: $613,022
- IRS 990 Sch. H line 7b Medicaid (net): $4,779,120
- IRS 990 total community benefit: $10,406,617 (2.8% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $2,571,967
- CMS S-10 line 23 col 1 (uninsured): $1,286,710
- CMS S-10 line 23 col 2 (insured): $1,285,257
- CMS S-10 line 30 (uncompensated care): $5,155,721
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,051,888 (29% of larger)
- Total expenses (IRS 990): $367,286,794
- Total operating expenses (CMS G-3): $367,287,019
- Home-county CDC SVI (2022): 29th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/42103565/202402279349302670/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=220084)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=42103565)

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
WHERE ein = '042103565';
```

Page: https://troveproject.com/hospitals/emerson-hospital/ (updated 2026-12-10). All Massachusetts hospitals: https://troveproject.com/hospitals/massachusetts/. Not medical, legal, or financial advice.
