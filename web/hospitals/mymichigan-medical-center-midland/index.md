# Mymichigan Medical Center Midland charity care (Midland, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Mymichigan Medical Center Midland in Midland, MI reported $6.7M ($6,691,327) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $9.2M ($9,167,971) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.5M larger than the IRS Schedule H figure (27% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,114,176 for uninsured patients (column 1) and $5,053,795 for insured patients (column 2).

The cost report also shows $19,760,163 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Mymichigan Medical Center Midland
- Location: Midland, Michigan
- EIN (IRS): 38-0833014
- CCN (CMS): 230222
- Ranked index position: #178 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,691,327
- IRS 990 Sch. H line 7a (c) gross: $6,691,327
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $11,268,383
- IRS 990 total community benefit: $21,715,158 (3.5% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $9,167,971
- CMS S-10 line 23 col 1 (uninsured): $4,114,176
- CMS S-10 line 23 col 2 (insured): $5,053,795
- CMS S-10 line 5 (DSH / provider tax): $19,760,163
- CMS S-10 line 30 (uncompensated care): $13,199,978
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$2,476,644 (27% of larger)
- Total expenses (IRS 990): $617,712,285
- Total operating expenses (CMS G-3): $589,327,031
- Home-county CDC SVI (2022): 17th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/380833014/202421369349302587/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=230222)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=380833014)

## Other ranked hospitals in Michigan

- [Ascension Providence Hospital](https://troveproject.com/hospitals/ascension-providence-hospital/index.md) (Southfield): IRS $2.7M, CMS $6.1M
- [Ascension St John Hospital](https://troveproject.com/hospitals/ascension-st-john-hospital/index.md) (Detroit): IRS $3.0M, CMS $5.6M
- [Ascension Borgess Hospital](https://troveproject.com/hospitals/ascension-borgess-hospital/index.md) (Kalamazoo): IRS $3.3M, CMS $5.3M
- [Edward W. Sparrow Hospital](https://troveproject.com/hospitals/edward-w-sparrow-hospital/index.md) (Lansing): IRS $12.1M, CMS $10.0M
- [W.A. Foote Memorial Hospital](https://troveproject.com/hospitals/w-a-foote-memorial-hospital/index.md) (Jackson): IRS $13.0M, CMS $11.0M
- [Ascension Macomb-Oakland Hospital](https://troveproject.com/hospitals/ascension-macomb-oakland-hospital/index.md) (Warren): IRS $3.5M, CMS $5.1M
- [Mclaren Macomb](https://troveproject.com/hospitals/mclaren-macomb/index.md) (Mt Clemens): IRS $2.7M, CMS $4.3M
- [Mymichigan Medical Center Alpena](https://troveproject.com/hospitals/mymichigan-medical-center-alpena/index.md) (Alpena): IRS $2.1M, CMS $3.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '380833014';
```

Page: https://troveproject.com/hospitals/mymichigan-medical-center-midland/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
