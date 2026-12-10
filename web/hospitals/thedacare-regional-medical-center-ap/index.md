# Thedacare Regional Medical Center Ap charity care (Appleton, Wisconsin, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Thedacare Regional Medical Center Ap in Appleton, WI reported $2.0M ($2,012,780) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.6M ($3,644,211) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.6M larger than the IRS Schedule H figure (45% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,531,661 for uninsured patients (column 1) and $2,112,550 for insured patients (column 2).

The cost report also shows $751,600 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Thedacare Regional Medical Center Ap
- Location: Appleton, Wisconsin
- EIN (IRS): 39-0824015
- CCN (CMS): 520160
- Ranked index position: #245 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,012,780
- IRS 990 Sch. H line 7a (c) gross: $2,012,780
- IRS 990 Sch. H line 7b Medicaid (net): $10,903,667
- IRS 990 total community benefit: $21,684,215 (6.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,644,211
- CMS S-10 line 23 col 1 (uninsured): $1,531,661
- CMS S-10 line 23 col 2 (insured): $2,112,550
- CMS S-10 line 5 (DSH / provider tax): $751,600
- CMS S-10 line 30 (uncompensated care): $6,442,332
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,631,431 (45% of larger)
- Total expenses (IRS 990): $327,834,413
- Total operating expenses (CMS G-3): $327,617,255
- Home-county CDC SVI (2022): 7th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/390824015/202313179349311961/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=520160)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=390824015)

## Other ranked hospitals in Wisconsin

- [Froedtert Mem. Lutheran Hospt.](https://troveproject.com/hospitals/froedtert-mem-lutheran-hospt/index.md) (Milwaukee): IRS $10.8M, CMS $15.4M
- [Froedtert South](https://troveproject.com/hospitals/froedtert-south/index.md) (Kenosha): IRS $3.7M, CMS $6.3M
- [Thedacare Regional Medical Center -](https://troveproject.com/hospitals/thedacare-regional-medical-center/index.md) (Neenah): IRS $2.0M, CMS $4.0M
- [Ascension Ne Wisconsin-St. Elizabeth](https://troveproject.com/hospitals/ascension-ne-wisconsin-st-elizabeth/index.md) (Appleton): IRS $2.9M, CMS $4.9M
- [Wheaton Franciscan Healthcare - All](https://troveproject.com/hospitals/wheaton-franciscan-healthcare-all/index.md) (Racine): IRS $5.8M, CMS $7.4M
- [Aspirus Wausau Hospital](https://troveproject.com/hospitals/aspirus-wausau-hospital/index.md) (Wausau): IRS $2.8M, CMS $4.2M
- [Ascension Se Wisconsin Hospital  Inc](https://troveproject.com/hospitals/ascension-se-wisconsin-hospital-inc/index.md) (Milwaukee): IRS $3.3M, CMS $4.6M
- [Meriter Hospital  Inc.](https://troveproject.com/hospitals/meriter-hospital-inc/index.md) (Madison): IRS $2.4M, CMS $3.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '390824015';
```

Page: https://troveproject.com/hospitals/thedacare-regional-medical-center-ap/ (updated 2026-12-10). All Wisconsin hospitals: https://troveproject.com/hospitals/wisconsin/. Not medical, legal, or financial advice.
