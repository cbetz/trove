# St. Lukes Wood River Medical Center charity care (Ketchum, Idaho, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), St. Lukes Wood River Medical Center in Ketchum, ID reported $1.9M ($1,925,374) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.9M ($1,857,405) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $68K larger than the CMS Worksheet S-10 figure (4% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,221,586 for uninsured patients (column 1) and $635,819 for insured patients (column 2).

The cost report also shows $1,305,269 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Lukes Wood River Medical Center
- Location: Ketchum, Idaho
- EIN (IRS): 84-1421665
- CCN (CMS): 131323
- Ranked index position: #470 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,925,374
- IRS 990 Sch. H line 7a (c) gross: $1,925,374
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $3,693,019 (4.2% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,857,405
- CMS S-10 line 23 col 1 (uninsured): $1,221,586
- CMS S-10 line 23 col 2 (insured): $635,819
- CMS S-10 line 5 (DSH / provider tax): $1,305,269
- CMS S-10 line 30 (uncompensated care): $3,783,151
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$67,969 (4% of larger)
- Total expenses (IRS 990): $88,153,100
- Total operating expenses (CMS G-3): $88,237,810
- Home-county CDC SVI (2022): 40th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/841421665/202402289349301405/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=131323)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=841421665)

## Other ranked hospitals in Idaho

- [Gritman Medical Center](https://troveproject.com/hospitals/gritman-medical-center/index.md) (Moscow): IRS $1.1M, CMS $5.6M
- [St. Lukes Nampa Medical Center](https://troveproject.com/hospitals/st-lukes-nampa-medical-center/index.md) (Nampa): IRS $3.8M, CMS $4.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '841421665';
```

Page: https://troveproject.com/hospitals/st-lukes-wood-river-medical-center/ (updated 2026-12-10). All Idaho hospitals: https://troveproject.com/hospitals/idaho/. Not medical, legal, or financial advice.
