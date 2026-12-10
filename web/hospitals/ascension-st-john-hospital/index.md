# Ascension St John Hospital charity care (Detroit, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Ascension St John Hospital in Detroit, MI reported $3.0M ($3,020,902) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.6M ($5,612,363) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.6M larger than the IRS Schedule H figure (46% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,884,555 for uninsured patients (column 1) and $727,808 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ascension St John Hospital
- Location: Detroit, Michigan
- EIN (IRS): 38-1359063
- CCN (CMS): 230165
- Ranked index position: #172 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,020,902
- IRS 990 Sch. H line 7a (c) gross: $3,020,902
- IRS 990 Sch. H line 7b Medicaid (net): $8,218,488
- IRS 990 total community benefit: $42,368,877 (4.2% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $5,612,363
- CMS S-10 line 23 col 1 (uninsured): $4,884,555
- CMS S-10 line 23 col 2 (insured): $727,808
- CMS S-10 line 30 (uncompensated care): $13,453,538
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$2,591,461 (46% of larger)
- Total expenses (IRS 990): $1,018,377,239
- Total operating expenses (CMS G-3): $1,018,061,570
- Home-county CDC SVI (2022): 86th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/381359063/202441349349308194/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=230165)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=381359063)

## Other ranked hospitals in Michigan

- [Ascension Providence Hospital](https://troveproject.com/hospitals/ascension-providence-hospital/index.md) (Southfield): IRS $2.7M, CMS $6.1M
- [Mymichigan Medical Center Midland](https://troveproject.com/hospitals/mymichigan-medical-center-midland/index.md) (Midland): IRS $6.7M, CMS $9.2M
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
WHERE ein = '381359063';
```

Page: https://troveproject.com/hospitals/ascension-st-john-hospital/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
