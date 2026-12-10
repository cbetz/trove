# Gritman Medical Center charity care (Moscow, Idaho, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Gritman Medical Center in Moscow, ID reported $1.1M ($1,123,546) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.6M ($5,619,922) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.5M larger than the IRS Schedule H figure (80% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $751,700 for uninsured patients (column 1) and $4,868,222 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Gritman Medical Center
- Location: Moscow, Idaho
- EIN (IRS): 82-0146328
- CCN (CMS): 131327
- Ranked index position: #118 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,123,546
- IRS 990 Sch. H line 7a (c) gross: $1,123,546
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $2,514,452 (2.5% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,619,922
- CMS S-10 line 23 col 1 (uninsured): $751,700
- CMS S-10 line 23 col 2 (insured): $4,868,222
- CMS S-10 line 30 (uncompensated care): $6,414,495
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$4,496,376 (80% of larger)
- Total expenses (IRS 990): $102,242,051
- Total operating expenses (CMS G-3): $98,320,880
- Home-county CDC SVI (2022): 28th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/820146328/202313129349302416/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=131327)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=820146328)

## Other ranked hospitals in Idaho

- [St. Lukes Nampa Medical Center](https://troveproject.com/hospitals/st-lukes-nampa-medical-center/index.md) (Nampa): IRS $3.8M, CMS $4.3M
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
WHERE ein = '820146328';
```

Page: https://troveproject.com/hospitals/gritman-medical-center/ (updated 2026-12-10). All Idaho hospitals: https://troveproject.com/hospitals/idaho/. Not medical, legal, or financial advice.
