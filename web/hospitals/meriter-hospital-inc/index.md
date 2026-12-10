# Meriter Hospital  Inc. charity care (Madison, Wisconsin, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Meriter Hospital  Inc. in Madison, WI reported $2.4M ($2,355,644) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.0M ($3,022,344) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $667K larger than the IRS Schedule H figure (22% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,781,461 for uninsured patients (column 1) and $1,240,883 for insured patients (column 2).

The cost report also shows $5,941,578 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Meriter Hospital  Inc.
- Location: Madison, Wisconsin
- EIN (IRS): 39-0806367
- CCN (CMS): 520089
- Ranked index position: #355 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,355,644
- IRS 990 Sch. H line 7a (c) gross: $2,355,644
- IRS 990 Sch. H line 7b Medicaid (net): $27,526,835
- IRS 990 total community benefit: $44,019,093 (8.1% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,022,344
- CMS S-10 line 23 col 1 (uninsured): $1,781,461
- CMS S-10 line 23 col 2 (insured): $1,240,883
- CMS S-10 line 5 (DSH / provider tax): $5,941,578
- CMS S-10 line 30 (uncompensated care): $6,483,645
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$666,700 (22% of larger)
- Total expenses (IRS 990): $546,370,086
- Total operating expenses (CMS G-3): $564,303,566
- Home-county CDC SVI (2022): 19th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/390806367/202333189349313138/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=520089)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=390806367)

## Other ranked hospitals in Wisconsin

- [Froedtert Mem. Lutheran Hospt.](https://troveproject.com/hospitals/froedtert-mem-lutheran-hospt/index.md) (Milwaukee): IRS $10.8M, CMS $15.4M
- [Froedtert South](https://troveproject.com/hospitals/froedtert-south/index.md) (Kenosha): IRS $3.7M, CMS $6.3M
- [Thedacare Regional Medical Center -](https://troveproject.com/hospitals/thedacare-regional-medical-center/index.md) (Neenah): IRS $2.0M, CMS $4.0M
- [Ascension Ne Wisconsin-St. Elizabeth](https://troveproject.com/hospitals/ascension-ne-wisconsin-st-elizabeth/index.md) (Appleton): IRS $2.9M, CMS $4.9M
- [Thedacare Regional Medical Center Ap](https://troveproject.com/hospitals/thedacare-regional-medical-center-ap/index.md) (Appleton): IRS $2.0M, CMS $3.6M
- [Wheaton Franciscan Healthcare - All](https://troveproject.com/hospitals/wheaton-franciscan-healthcare-all/index.md) (Racine): IRS $5.8M, CMS $7.4M
- [Aspirus Wausau Hospital](https://troveproject.com/hospitals/aspirus-wausau-hospital/index.md) (Wausau): IRS $2.8M, CMS $4.2M
- [Ascension Se Wisconsin Hospital  Inc](https://troveproject.com/hospitals/ascension-se-wisconsin-hospital-inc/index.md) (Milwaukee): IRS $3.3M, CMS $4.6M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '390806367';
```

Page: https://troveproject.com/hospitals/meriter-hospital-inc/ (updated 2026-12-10). All Wisconsin hospitals: https://troveproject.com/hospitals/wisconsin/. Not medical, legal, or financial advice.
