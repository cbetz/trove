# Edward W. Sparrow Hospital charity care (Lansing, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Edward W. Sparrow Hospital in Lansing, MI reported $12.1M ($12,060,537) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $10.0M ($10,036,691) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $2.0M larger than the CMS Worksheet S-10 figure (17% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $8,327,548 for uninsured patients (column 1) and $1,709,143 for insured patients (column 2).

The cost report also shows $46,218,674 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Edward W. Sparrow Hospital
- Location: Lansing, Michigan
- EIN (IRS): 38-1360584
- CCN (CMS): 230230
- Ranked index position: #205 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $12,060,537
- IRS 990 Sch. H line 7a (c) gross: $12,060,537
- IRS 990 Sch. H line 7b Medicaid (net): $52,215,781
- IRS 990 total community benefit: $86,336,705 (7.5% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $10,036,691
- CMS S-10 line 23 col 1 (uninsured): $8,327,548
- CMS S-10 line 23 col 2 (insured): $1,709,143
- CMS S-10 line 5 (DSH / provider tax): $46,218,674
- CMS S-10 line 30 (uncompensated care): $16,446,459
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): −$2,023,846 (17% of larger)
- Total expenses (IRS 990): $1,145,600,461
- Total operating expenses (CMS G-3): $1,165,856,133
- Home-county CDC SVI (2022): 58th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/381360584/202522389349301037/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=230230)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=381360584)

## Other ranked hospitals in Michigan

- [Ascension Providence Hospital](https://troveproject.com/hospitals/ascension-providence-hospital/index.md) (Southfield): IRS $2.7M, CMS $6.1M
- [Ascension St John Hospital](https://troveproject.com/hospitals/ascension-st-john-hospital/index.md) (Detroit): IRS $3.0M, CMS $5.6M
- [Mymichigan Medical Center Midland](https://troveproject.com/hospitals/mymichigan-medical-center-midland/index.md) (Midland): IRS $6.7M, CMS $9.2M
- [Ascension Borgess Hospital](https://troveproject.com/hospitals/ascension-borgess-hospital/index.md) (Kalamazoo): IRS $3.3M, CMS $5.3M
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
WHERE ein = '381360584';
```

Page: https://troveproject.com/hospitals/edward-w-sparrow-hospital/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
