# Christus Mf - Sulphur Springs charity care (Sulphur Springs, Texas, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Christus Mf - Sulphur Springs in Sulphur Springs, TX reported $8.5M ($8,525,262) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $11.2M ($11,184,622) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.7M larger than the IRS Schedule H figure (24% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $7,843,155 for uninsured patients (column 1) and $3,341,467 for insured patients (column 2).

The cost report also shows $12,709,714 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Christus Mf - Sulphur Springs
- Location: Sulphur Springs, Texas
- EIN (IRS): 81-1708177
- CCN (CMS): 450236
- Ranked index position: #168 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,525,262
- IRS 990 Sch. H line 7a (c) gross: $8,525,262
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $9,595,694 (8.5% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $11,184,622
- CMS S-10 line 23 col 1 (uninsured): $7,843,155
- CMS S-10 line 23 col 2 (insured): $3,341,467
- CMS S-10 line 5 (DSH / provider tax): $12,709,714
- CMS S-10 line 30 (uncompensated care): $11,935,073
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$2,659,360 (24% of larger)
- Total expenses (IRS 990): $113,391,344
- Total operating expenses (CMS G-3): $109,497,730
- Home-county CDC SVI (2022): 75th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/811708177/202431299349300518/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=450236)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=811708177)

## Other ranked hospitals in Texas

- [Hendrick Medical Center](https://troveproject.com/hospitals/hendrick-medical-center/index.md) (Abilene): IRS $4.5M, CMS $24.5M
- [Ascension Providence](https://troveproject.com/hospitals/ascension-providence/index.md) (Waco): IRS $7.3M, CMS $24.5M
- [Cook Childrens Medical Center](https://troveproject.com/hospitals/cook-childrens-medical-center/index.md) (Fort Worth): IRS $11.3M, CMS $26.8M
- [Good Shepherd Medical Center](https://troveproject.com/hospitals/good-shepherd-medical-center-tx/index.md) (Longview): IRS $40.4M, CMS $51.7M
- [Peterson Regional Medical Center](https://troveproject.com/hospitals/peterson-regional-medical-center/index.md) (Kerrville): IRS $5.9M, CMS $15.3M
- [Chi St Lukes Health Baylor Med Ctr](https://troveproject.com/hospitals/chi-st-lukes-health-baylor-med-ctr/index.md) (Houston): IRS $23.7M, CMS $32.2M
- [Mission Regional Medical Center](https://troveproject.com/hospitals/mission-regional-medical-center/index.md) (Mission): IRS $21.5M, CMS $13.7M
- [Huntsville Memorial](https://troveproject.com/hospitals/huntsville-memorial/index.md) (Huntsville): IRS $13.8M, CMS $6.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '811708177';
```

Page: https://troveproject.com/hospitals/christus-mf-sulphur-springs/ (updated 2026-12-10). All Texas hospitals: https://troveproject.com/hospitals/texas/. Not medical, legal, or financial advice.
