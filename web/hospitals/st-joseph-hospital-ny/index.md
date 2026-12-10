# St. Joseph Hospital charity care (Bethpage, New York, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), St. Joseph Hospital in Bethpage, NY reported $1.6M ($1,556,467) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.7M ($2,668,342) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.1M larger than the IRS Schedule H figure (42% of the larger figure).

On IRS Schedule H line 7a, St. Joseph Hospital reported $1,978,461 in gross expense (column c) minus $421,994 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $577,327 for uninsured patients (column 1) and $2,091,015 for insured patients (column 2).

The cost report also shows −$107,833 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Joseph Hospital
- Location: Bethpage, New York
- EIN (IRS): 11-3438973
- CCN (CMS): 330332
- Ranked index position: #296 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,556,467
- IRS 990 Sch. H line 7a (c) gross: $1,978,461
- IRS 990 Sch. H line 7a (d) offset: $421,994
- IRS 990 Sch. H line 7b Medicaid (net): $7,391,114
- IRS 990 total community benefit: $11,397,730 (6.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,668,342
- CMS S-10 line 23 col 1 (uninsured): $577,327
- CMS S-10 line 23 col 2 (insured): $2,091,015
- CMS S-10 line 5 (DSH / provider tax): −$107,833
- CMS S-10 line 30 (uncompensated care): $3,833,793
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,111,875 (42% of larger)
- Total expenses (IRS 990): $166,810,431
- Total operating expenses (CMS G-3): $166,576,436
- Home-county CDC SVI (2022): 28th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/113438973/202333189349312833/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=330332)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=113438973)

## Other ranked hospitals in New York

- [Long Island Jewish Medical Center](https://troveproject.com/hospitals/long-island-jewish-medical-center/index.md) (New Hyde Park): IRS $73.0M, CMS $36.9M
- [North Shore University Hospital](https://troveproject.com/hospitals/north-shore-university-hospital/index.md) (Manhasset): IRS $58.9M, CMS $26.9M
- [Maimonides Medical Center](https://troveproject.com/hospitals/maimonides-medical-center/index.md) (Brooklyn): IRS $45.9M, CMS $20.1M
- [Lenox Hill Hospital](https://troveproject.com/hospitals/lenox-hill-hospital/index.md) (New York): IRS $40.7M, CMS $22.0M
- [Montefiore Medical Center](https://troveproject.com/hospitals/montefiore-medical-center/index.md) (Bronx): IRS $38.9M, CMS $24.0M
- [Nyu Langone Hospitals](https://troveproject.com/hospitals/nyu-langone-hospitals/index.md) (New York): IRS $77.0M, CMS $89.3M
- [South Shore University Hospital](https://troveproject.com/hospitals/south-shore-university-hospital/index.md) (Bay Shore): IRS $23.6M, CMS $13.7M
- [Sbh Health System](https://troveproject.com/hospitals/sbh-health-system/index.md) (Bronx): IRS $3.5M, CMS $12.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '113438973';
```

Page: https://troveproject.com/hospitals/st-joseph-hospital-ny/ (updated 2026-12-10). All New York hospitals: https://troveproject.com/hospitals/new-york/. Not medical, legal, or financial advice.
