# Texas Health Hospital Allen charity care (Allen, Texas, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Texas Health Hospital Allen in Allen, TX reported $4.8M ($4,769,252) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.3M ($5,340,096) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $571K larger than the IRS Schedule H figure (11% of the larger figure).

On IRS Schedule H line 7a, Texas Health Hospital Allen reported $4,900,588 in gross expense (column c) minus $131,336 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $5,190,696 for uninsured patients (column 1) and $149,400 for insured patients (column 2).

The cost report also shows $554,844 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Texas Health Hospital Allen
- Location: Allen, Texas
- EIN (IRS): 75-2890358
- CCN (CMS): 450840
- Ranked index position: #370 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,769,252
- IRS 990 Sch. H line 7a (c) gross: $4,900,588
- IRS 990 Sch. H line 7a (d) offset: $131,336
- IRS 990 Sch. H line 7b Medicaid (net): $1,136,299
- IRS 990 total community benefit: $6,782,881 (5.5% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,340,096
- CMS S-10 line 23 col 1 (uninsured): $5,190,696
- CMS S-10 line 23 col 2 (insured): $149,400
- CMS S-10 line 5 (DSH / provider tax): $554,844
- CMS S-10 line 30 (uncompensated care): $9,693,122
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$570,844 (11% of larger)
- Total expenses (IRS 990): $122,560,586
- Total operating expenses (CMS G-3): $122,565,074
- Home-county CDC SVI (2022): 30th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/752890358/202313129349301236/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=450840)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=752890358)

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
WHERE ein = '752890358';
```

Page: https://troveproject.com/hospitals/texas-health-hospital-allen/ (updated 2026-12-10). All Texas hospitals: https://troveproject.com/hospitals/texas/. Not medical, legal, or financial advice.
