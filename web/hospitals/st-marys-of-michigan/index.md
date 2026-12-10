# St. Marys Of Michigan charity care (Saginaw, Michigan, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St. Marys Of Michigan in Saginaw, MI reported $1.9M ($1,868,192) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.4M ($2,355,843) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $488K larger than the IRS Schedule H figure (21% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,755,182 for uninsured patients (column 1) and $600,661 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Marys Of Michigan
- Location: Saginaw, Michigan
- EIN (IRS): 38-0997730
- CCN (CMS): 230077
- Ranked index position: #382 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,868,192
- IRS 990 Sch. H line 7a (c) gross: $1,868,192
- IRS 990 Sch. H line 7b Medicaid (net): $10,934,135
- IRS 990 total community benefit: $20,103,403 (5.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $2,355,843
- CMS S-10 line 23 col 1 (uninsured): $1,755,182
- CMS S-10 line 23 col 2 (insured): $600,661
- CMS S-10 line 30 (uncompensated care): $6,329,283
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$487,651 (21% of larger)
- Total expenses (IRS 990): $349,979,155
- Total operating expenses (CMS G-3): $348,786,585
- Home-county CDC SVI (2022): 67th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/380997730/202401329349300500/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=230077)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=380997730)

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
WHERE ein = '380997730';
```

Page: https://troveproject.com/hospitals/st-marys-of-michigan/ (updated 2026-12-10). All Michigan hospitals: https://troveproject.com/hospitals/michigan/. Not medical, legal, or financial advice.
