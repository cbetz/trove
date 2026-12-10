# Brockton Hospital  Inc. charity care (Brockton, Massachusetts, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Brockton Hospital  Inc. in Brockton, MA reported $4.1M ($4,131,185) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.0M ($3,965,446) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $166K larger than the CMS Worksheet S-10 figure (4% of the larger figure).

On IRS Schedule H line 7a, Brockton Hospital  Inc. reported $5,036,704 in gross expense (column c) minus $905,519 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $3,842,589 for uninsured patients (column 1) and $122,857 for insured patients (column 2).

The cost report also shows $22,340,165 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Brockton Hospital  Inc.
- Location: Brockton, Massachusetts
- EIN (IRS): 22-2472997
- CCN (CMS): 220052
- Ranked index position: #457 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,131,185
- IRS 990 Sch. H line 7a (c) gross: $5,036,704
- IRS 990 Sch. H line 7a (d) offset: $905,519
- IRS 990 Sch. H line 7b Medicaid (net): $42,043,038
- IRS 990 total community benefit: $52,127,590 (16.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $3,965,446
- CMS S-10 line 23 col 1 (uninsured): $3,842,589
- CMS S-10 line 23 col 2 (insured): $122,857
- CMS S-10 line 5 (DSH / provider tax): $22,340,165
- CMS S-10 line 30 (uncompensated care): $9,017,896
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$165,739 (4% of larger)
- Total expenses (IRS 990): $317,198,182
- Total operating expenses (CMS G-3): $317,198,185
- Home-county CDC SVI (2022): 31st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/222472997/202432219349301233/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=220052)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=222472997)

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
WHERE ein = '222472997';
```

Page: https://troveproject.com/hospitals/brockton-hospital-inc/ (updated 2026-12-10). All Massachusetts hospitals: https://troveproject.com/hospitals/massachusetts/. Not medical, legal, or financial advice.
