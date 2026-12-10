# Mclaren Macomb charity care (Mt Clemens, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Mclaren Macomb in Mt Clemens, MI reported $2.7M ($2,662,072) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.3M ($4,254,260) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.6M larger than the IRS Schedule H figure (37% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,222,195 for uninsured patients (column 1) and $2,032,065 for insured patients (column 2).

The cost report also shows $19,181,004 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Mclaren Macomb
- Location: Mt Clemens, Michigan
- EIN (IRS): 38-1218516
- CCN (CMS): 230227
- Ranked index position: #251 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,662,072
- IRS 990 Sch. H line 7a (c) gross: $2,662,072
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $15,441,677 (4.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $4,254,260
- CMS S-10 line 23 col 1 (uninsured): $2,222,195
- CMS S-10 line 23 col 2 (insured): $2,032,065
- CMS S-10 line 5 (DSH / provider tax): $19,181,004
- CMS S-10 line 30 (uncompensated care): $7,828,829
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$1,592,188 (37% of larger)
- Total expenses (IRS 990): $383,027,503
- Total operating expenses (CMS G-3): $374,717,660
- Home-county CDC SVI (2022): 41st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/381218516/202530159349300938/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=230227)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=381218516)

## Other ranked hospitals in Michigan

- [Ascension Providence Hospital](https://troveproject.com/hospitals/ascension-providence-hospital/index.md) (Southfield): IRS $2.7M, CMS $6.1M
- [Ascension St John Hospital](https://troveproject.com/hospitals/ascension-st-john-hospital/index.md) (Detroit): IRS $3.0M, CMS $5.6M
- [Mymichigan Medical Center Midland](https://troveproject.com/hospitals/mymichigan-medical-center-midland/index.md) (Midland): IRS $6.7M, CMS $9.2M
- [Ascension Borgess Hospital](https://troveproject.com/hospitals/ascension-borgess-hospital/index.md) (Kalamazoo): IRS $3.3M, CMS $5.3M
- [Edward W. Sparrow Hospital](https://troveproject.com/hospitals/edward-w-sparrow-hospital/index.md) (Lansing): IRS $12.1M, CMS $10.0M
- [W.A. Foote Memorial Hospital](https://troveproject.com/hospitals/w-a-foote-memorial-hospital/index.md) (Jackson): IRS $13.0M, CMS $11.0M
- [Ascension Macomb-Oakland Hospital](https://troveproject.com/hospitals/ascension-macomb-oakland-hospital/index.md) (Warren): IRS $3.5M, CMS $5.1M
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
WHERE ein = '381218516';
```

Page: https://troveproject.com/hospitals/mclaren-macomb/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
