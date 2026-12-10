# Aspirus Wausau Hospital charity care (Wausau, Wisconsin, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Aspirus Wausau Hospital in Wausau, WI reported $2.8M ($2,819,816) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.2M ($4,216,325) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.4M larger than the IRS Schedule H figure (33% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $3,266,799 for uninsured patients (column 1) and $949,526 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Aspirus Wausau Hospital
- Location: Wausau, Wisconsin
- EIN (IRS): 39-1138241
- CCN (CMS): 520030
- Ranked index position: #267 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,819,816
- IRS 990 Sch. H line 7a (c) gross: $2,819,816
- IRS 990 Sch. H line 7b Medicaid (net): $50,268,863
- IRS 990 total community benefit: $71,627,478 (11.3% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $4,216,325
- CMS S-10 line 23 col 1 (uninsured): $3,266,799
- CMS S-10 line 23 col 2 (insured): $949,526
- CMS S-10 line 30 (uncompensated care): $6,470,517
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,396,509 (33% of larger)
- Total expenses (IRS 990): $632,576,451
- Total operating expenses (CMS G-3): $625,645,212
- Home-county CDC SVI (2022): 15th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/391138241/202411369349303826/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=520030)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=391138241)

## Other ranked hospitals in Wisconsin

- [Froedtert Mem. Lutheran Hospt.](https://troveproject.com/hospitals/froedtert-mem-lutheran-hospt/index.md) (Milwaukee): IRS $10.8M, CMS $15.4M
- [Froedtert South](https://troveproject.com/hospitals/froedtert-south/index.md) (Kenosha): IRS $3.7M, CMS $6.3M
- [Thedacare Regional Medical Center -](https://troveproject.com/hospitals/thedacare-regional-medical-center/index.md) (Neenah): IRS $2.0M, CMS $4.0M
- [Ascension Ne Wisconsin-St. Elizabeth](https://troveproject.com/hospitals/ascension-ne-wisconsin-st-elizabeth/index.md) (Appleton): IRS $2.9M, CMS $4.9M
- [Thedacare Regional Medical Center Ap](https://troveproject.com/hospitals/thedacare-regional-medical-center-ap/index.md) (Appleton): IRS $2.0M, CMS $3.6M
- [Wheaton Franciscan Healthcare - All](https://troveproject.com/hospitals/wheaton-franciscan-healthcare-all/index.md) (Racine): IRS $5.8M, CMS $7.4M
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
WHERE ein = '391138241';
```

Page: https://troveproject.com/hospitals/aspirus-wausau-hospital/ (updated 2026-12-10). All Wisconsin hospitals: https://troveproject.com/hospitals/wisconsin/. Not medical, legal, or financial advice.
