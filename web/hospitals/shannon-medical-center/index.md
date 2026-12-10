# Shannon Medical Center charity care (San Angelo, Texas, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Shannon Medical Center in San Angelo, TX reported $19.5M ($19,490,081) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $20.9M ($20,912,013) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.4M larger than the IRS Schedule H figure (7% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $15,339,320 for uninsured patients (column 1) and $5,572,693 for insured patients (column 2).

The cost report also shows $6,944,178 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Shannon Medical Center
- Location: San Angelo, Texas
- EIN (IRS): 75-2559845
- CCN (CMS): 450571
- Ranked index position: #264 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $19,490,081
- IRS 990 Sch. H line 7a (c) gross: $19,490,081
- IRS 990 total community benefit: $48,129,831 (8.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $20,912,013
- CMS S-10 line 23 col 1 (uninsured): $15,339,320
- CMS S-10 line 23 col 2 (insured): $5,572,693
- CMS S-10 line 5 (DSH / provider tax): $6,944,178
- CMS S-10 line 30 (uncompensated care): $31,954,547
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,421,932 (7% of larger)
- Total expenses (IRS 990): $559,564,394
- Total operating expenses (CMS G-3): $559,502,751
- Home-county CDC SVI (2022): 81st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/752559845/202442289349302359/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=450571)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=752559845)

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
WHERE ein = '752559845';
```

Page: https://troveproject.com/hospitals/shannon-medical-center/ (updated 2026-12-10). All Texas hospitals: https://troveproject.com/hospitals/texas/. Not medical, legal, or financial advice.
