# Ephraim Mcdowell Reg Med Ctr charity care (Danville, Kentucky, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Ephraim Mcdowell Reg Med Ctr in Danville, KY reported $2.5M ($2,538,979) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.1M ($2,117,794) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $421K larger than the CMS Worksheet S-10 figure (17% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,109,266 for uninsured patients (column 1) and $1,008,528 for insured patients (column 2).

The cost report also shows $23,352,828 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ephraim Mcdowell Reg Med Ctr
- Location: Danville, Kentucky
- EIN (IRS): 61-0492356
- CCN (CMS): 180048
- Ranked index position: #392 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,538,979
- IRS 990 Sch. H line 7a (c) gross: $2,538,979
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $2,538,979 (1.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $2,117,794
- CMS S-10 line 23 col 1 (uninsured): $1,109,266
- CMS S-10 line 23 col 2 (insured): $1,008,528
- CMS S-10 line 5 (DSH / provider tax): $23,352,828
- CMS S-10 line 30 (uncompensated care): $4,567,064
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$421,185 (17% of larger)
- Total expenses (IRS 990): $254,289,997
- Total operating expenses (CMS G-3): $251,944,900
- Home-county CDC SVI (2022): 53rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/610492356/202402289349304300/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=180048)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=610492356)

## Other ranked hospitals in Kentucky

- [University Of Louisville Hospital](https://troveproject.com/hospitals/university-of-louisville-hospital/index.md) (Louisville): IRS $7.1M, CMS $10.2M
- [Baptist Health Madisonville](https://troveproject.com/hospitals/baptist-health-madisonville/index.md) (Madisonville): IRS $4.3M, CMS $1.7M
- [Deaconess Henderson Hospital](https://troveproject.com/hospitals/deaconess-henderson-hospital/index.md) (Henderson): IRS $1.6M, CMS $3.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '610492356';
```

Page: https://troveproject.com/hospitals/ephraim-mcdowell-reg-med-ctr/ (updated 2026-12-10). All Kentucky hospitals: https://troveproject.com/hospitals/kentucky/. Not medical, legal, or financial advice.
