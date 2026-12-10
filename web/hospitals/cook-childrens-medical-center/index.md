# Cook Childrens Medical Center charity care (Fort Worth, Texas, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Cook Childrens Medical Center in Fort Worth, TX reported $11.3M ($11,319,303) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $26.8M ($26,777,615) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $15.5M larger than the IRS Schedule H figure (58% of the larger figure).

On IRS Schedule H line 7a, Cook Childrens Medical Center reported $13,639,741 in gross expense (column c) minus $2,320,438 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $26,777,615 for uninsured patients (column 1) and not reported for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Cook Childrens Medical Center
- Location: Fort Worth, Texas
- EIN (IRS): 75-2051646
- CCN (CMS): 453300
- Ranked index position: #21 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $11,319,303
- IRS 990 Sch. H line 7a (c) gross: $13,639,741
- IRS 990 Sch. H line 7a (d) offset: $2,320,438
- IRS 990 Sch. H line 7b Medicaid (net): $130,847,837
- IRS 990 total community benefit: $242,837,121 (16.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $26,777,615
- CMS S-10 line 23 col 1 (uninsured): $26,777,615
- CMS S-10 line 30 (uncompensated care): $50,895,768
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled with audit
- Difference (CMS − IRS): +$15,458,312 (58% of larger)
- Total expenses (IRS 990): $1,521,897,393
- Total operating expenses (CMS G-3): $1,449,830,341
- Home-county CDC SVI (2022): 76th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/752051646/202412279349300236/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=453300)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=752051646)

## Other ranked hospitals in Texas

- [Hendrick Medical Center](https://troveproject.com/hospitals/hendrick-medical-center/index.md) (Abilene): IRS $4.5M, CMS $24.5M
- [Ascension Providence](https://troveproject.com/hospitals/ascension-providence/index.md) (Waco): IRS $7.3M, CMS $24.5M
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
WHERE ein = '752051646';
```

Page: https://troveproject.com/hospitals/cook-childrens-medical-center/ (updated 2026-12-10). All Texas hospitals: https://troveproject.com/hospitals/texas/. Not medical, legal, or financial advice.
