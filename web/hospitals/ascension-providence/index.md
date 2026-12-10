# Ascension Providence charity care (Waco, Texas, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Ascension Providence in Waco, TX reported $7.3M ($7,326,135) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $24.5M ($24,489,266) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $17.2M larger than the IRS Schedule H figure (70% of the larger figure).

On IRS Schedule H line 7a, Ascension Providence reported $16,212,968 in gross expense (column c) minus $8,886,833 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $21,298,035 for uninsured patients (column 1) and $3,191,231 for insured patients (column 2).

The cost report also shows $13,150,348 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ascension Providence
- Location: Waco, Texas
- EIN (IRS): 74-1109636
- CCN (CMS): 450042
- Ranked index position: #17 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,326,135
- IRS 990 Sch. H line 7a (c) gross: $16,212,968
- IRS 990 Sch. H line 7a (d) offset: $8,886,833
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $8,745,329 (2.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $24,489,266
- CMS S-10 line 23 col 1 (uninsured): $21,298,035
- CMS S-10 line 23 col 2 (insured): $3,191,231
- CMS S-10 line 5 (DSH / provider tax): $13,150,348
- CMS S-10 line 30 (uncompensated care): $31,140,061
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$17,163,131 (70% of larger)
- Total expenses (IRS 990): $322,905,352
- Total operating expenses (CMS G-3): $322,100,939
- Home-county CDC SVI (2022): 89th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/741109636/202441359349310174/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=450042)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=741109636)

## Other ranked hospitals in Texas

- [Hendrick Medical Center](https://troveproject.com/hospitals/hendrick-medical-center/index.md) (Abilene): IRS $4.5M, CMS $24.5M
- [Cook Childrens Medical Center](https://troveproject.com/hospitals/cook-childrens-medical-center/index.md) (Fort Worth): IRS $11.3M, CMS $26.8M
- [Good Shepherd Medical Center](https://troveproject.com/hospitals/good-shepherd-medical-center-tx/index.md) (Longview): IRS $40.4M, CMS $51.7M
- [Peterson Regional Medical Center](https://troveproject.com/hospitals/peterson-regional-medical-center/index.md) (Kerrville): IRS $5.9M, CMS $15.3M
- [Chi St Lukes Health Baylor Med Ctr](https://troveproject.com/hospitals/chi-st-lukes-health-baylor-med-ctr/index.md) (Houston): IRS $23.7M, CMS $32.2M
- [Mission Regional Medical Center](https://troveproject.com/hospitals/mission-regional-medical-center/index.md) (Mission): IRS $21.5M, CMS $13.7M
- [Huntsville Memorial](https://troveproject.com/hospitals/huntsville-memorial/index.md) (Huntsville): IRS $13.8M, CMS $6.7M
- [Christus Mother Frances Hosp-Tyler](https://troveproject.com/hospitals/christus-mother-frances-hosp-tyler/index.md) (Tyler): IRS $51.7M, CMS $57.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '741109636';
```

Page: https://troveproject.com/hospitals/ascension-providence/ (updated 2026-12-10). All Texas hospitals: https://troveproject.com/hospitals/texas/. Not medical, legal, or financial advice.
