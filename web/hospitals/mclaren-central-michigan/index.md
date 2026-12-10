# Mclaren Central Michigan charity care (Mt Pleasant, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Mclaren Central Michigan in Mt Pleasant, MI reported $1.1M ($1,114,333) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.3M ($1,315,009) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $201K larger than the IRS Schedule H figure (15% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $691,548 for uninsured patients (column 1) and $623,461 for insured patients (column 2).

The cost report also shows $5,143,923 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Mclaren Central Michigan
- Location: Mt Pleasant, Michigan
- EIN (IRS): 38-1420304
- CCN (CMS): 230080
- Ranked index position: #445 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,114,333
- IRS 990 Sch. H line 7a (c) gross: $1,114,333
- IRS 990 Sch. H line 7b Medicaid (net): $10,350,834
- IRS 990 total community benefit: $11,612,791 (7.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,315,009
- CMS S-10 line 23 col 1 (uninsured): $691,548
- CMS S-10 line 23 col 2 (insured): $623,461
- CMS S-10 line 5 (DSH / provider tax): $5,143,923
- CMS S-10 line 30 (uncompensated care): $2,507,063
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$200,676 (15% of larger)
- Total expenses (IRS 990): $166,322,461
- Total operating expenses (CMS G-3): $163,309,616
- Home-county CDC SVI (2022): 57th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/381420304/202530159349301568/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=230080)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=381420304)

## Other ranked hospitals in Michigan

- [Ascension Providence Hospital](https://troveproject.com/hospitals/ascension-providence-hospital/index.md) (Southfield): IRS $2.7M, CMS $6.1M
- [Ascension St John Hospital](https://troveproject.com/hospitals/ascension-st-john-hospital/index.md) (Detroit): IRS $3.0M, CMS $5.6M
- [Mymichigan Medical Center Midland](https://troveproject.com/hospitals/mymichigan-medical-center-midland/index.md) (Midland): IRS $6.7M, CMS $9.2M
- [Ascension Borgess Hospital](https://troveproject.com/hospitals/ascension-borgess-hospital/index.md) (Kalamazoo): IRS $3.3M, CMS $5.3M
- [Edward W. Sparrow Hospital](https://troveproject.com/hospitals/edward-w-sparrow-hospital/index.md) (Lansing): IRS $12.1M, CMS $10.0M
- [W.A. Foote Memorial Hospital](https://troveproject.com/hospitals/w-a-foote-memorial-hospital/index.md) (Jackson): IRS $13.0M, CMS $11.0M
- [Ascension Macomb-Oakland Hospital](https://troveproject.com/hospitals/ascension-macomb-oakland-hospital/index.md) (Warren): IRS $3.5M, CMS $5.1M
- [Mclaren Macomb](https://troveproject.com/hospitals/mclaren-macomb/index.md) (Mt Clemens): IRS $2.7M, CMS $4.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '381420304';
```

Page: https://troveproject.com/hospitals/mclaren-central-michigan/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
