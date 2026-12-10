# St. Lukes Nampa Medical Center charity care (Nampa, Idaho, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), St. Lukes Nampa Medical Center in Nampa, ID reported $3.8M ($3,805,788) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.3M ($4,311,860) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $506K larger than the IRS Schedule H figure (12% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,833,562 for uninsured patients (column 1) and $1,478,298 for insured patients (column 2).

The cost report also shows $4,688,452 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Lukes Nampa Medical Center
- Location: Nampa, Idaho
- EIN (IRS): 82-1162805
- CCN (CMS): 130071
- Ranked index position: #378 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,805,788
- IRS 990 Sch. H line 7a (c) gross: $3,805,788
- IRS 990 Sch. H line 7b Medicaid (net): $3,888,838
- IRS 990 total community benefit: $17,642,478 (7.5% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $4,311,860
- CMS S-10 line 23 col 1 (uninsured): $2,833,562
- CMS S-10 line 23 col 2 (insured): $1,478,298
- CMS S-10 line 5 (DSH / provider tax): $4,688,452
- CMS S-10 line 30 (uncompensated care): $9,241,339
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$506,072 (12% of larger)
- Total expenses (IRS 990): $236,025,490
- Total operating expenses (CMS G-3): $236,471,647
- Home-county CDC SVI (2022): 19th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/821162805/202402289349300010/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=130071)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=821162805)

## Other ranked hospitals in Idaho

- [Gritman Medical Center](https://troveproject.com/hospitals/gritman-medical-center/index.md) (Moscow): IRS $1.1M, CMS $5.6M
- [St. Lukes Wood River Medical Center](https://troveproject.com/hospitals/st-lukes-wood-river-medical-center/index.md) (Ketchum): IRS $1.9M, CMS $1.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '821162805';
```

Page: https://troveproject.com/hospitals/st-lukes-nampa-medical-center/ (updated 2026-12-10). All Idaho hospitals: https://troveproject.com/hospitals/idaho/. Not medical, legal, or financial advice.
