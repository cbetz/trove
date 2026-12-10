# Ascension Borgess Hospital charity care (Kalamazoo, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Ascension Borgess Hospital in Kalamazoo, MI reported $3.3M ($3,263,049) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.3M ($5,349,032) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.1M larger than the IRS Schedule H figure (39% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $3,306,993 for uninsured patients (column 1) and $2,042,039 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ascension Borgess Hospital
- Location: Kalamazoo, Michigan
- EIN (IRS): 38-1360526
- CCN (CMS): 230117
- Ranked index position: #198 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,263,049
- IRS 990 Sch. H line 7a (c) gross: $3,263,049
- IRS 990 Sch. H line 7b Medicaid (net): $36,766,312
- IRS 990 total community benefit: $62,573,280 (12.0% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $5,349,032
- CMS S-10 line 23 col 1 (uninsured): $3,306,993
- CMS S-10 line 23 col 2 (insured): $2,042,039
- CMS S-10 line 30 (uncompensated care): $9,541,171
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$2,085,983 (39% of larger)
- Total expenses (IRS 990): $521,868,807
- Total operating expenses (CMS G-3): $509,525,520
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/381360526/202431319349305128/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=230117)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=381360526)

## Other ranked hospitals in Michigan

- [Ascension Providence Hospital](https://troveproject.com/hospitals/ascension-providence-hospital/index.md) (Southfield): IRS $2.7M, CMS $6.1M
- [Ascension St John Hospital](https://troveproject.com/hospitals/ascension-st-john-hospital/index.md) (Detroit): IRS $3.0M, CMS $5.6M
- [Mymichigan Medical Center Midland](https://troveproject.com/hospitals/mymichigan-medical-center-midland/index.md) (Midland): IRS $6.7M, CMS $9.2M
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
WHERE ein = '381360526';
```

Page: https://troveproject.com/hospitals/ascension-borgess-hospital/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
