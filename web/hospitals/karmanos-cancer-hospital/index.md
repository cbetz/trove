# Karmanos Cancer Hospital charity care (Detroit, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Karmanos Cancer Hospital in Detroit, MI reported $1.7M ($1,740,842) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.3M ($1,278,387) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $462K larger than the CMS Worksheet S-10 figure (27% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $662,044 for uninsured patients (column 1) and $616,343 for insured patients (column 2).

The cost report also shows $13,953,164 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Karmanos Cancer Hospital
- Location: Detroit, Michigan
- EIN (IRS): 20-1649466
- CCN (CMS): 230297
- Ranked index position: #385 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,740,842
- IRS 990 Sch. H line 7a (c) gross: $1,740,842
- IRS 990 Sch. H line 7b Medicaid (net): $25,785,894
- IRS 990 total community benefit: $27,526,736 (6.3% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,278,387
- CMS S-10 line 23 col 1 (uninsured): $662,044
- CMS S-10 line 23 col 2 (insured): $616,343
- CMS S-10 line 5 (DSH / provider tax): $13,953,164
- CMS S-10 line 30 (uncompensated care): $2,770,783
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: reopened
- Difference (CMS − IRS): −$462,455 (27% of larger)
- Total expenses (IRS 990): $434,686,052
- Total operating expenses (CMS G-3): $419,162,172
- Home-county CDC SVI (2022): 86th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/201649466/202510159349301276/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=230297)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=201649466)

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
WHERE ein = '201649466';
```

Page: https://troveproject.com/hospitals/karmanos-cancer-hospital/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
