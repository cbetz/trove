# Ball Memorial Hospital charity care (Muncie, Indiana, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Ball Memorial Hospital in Muncie, IN reported $5.8M ($5,784,744) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.4M ($7,431,212) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.6M larger than the IRS Schedule H figure (22% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $5,989,805 for uninsured patients (column 1) and $1,441,407 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ball Memorial Hospital
- Location: Muncie, Indiana
- EIN (IRS): 35-0867958
- CCN (CMS): 150089
- Ranked index position: #242 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,784,744
- IRS 990 Sch. H line 7a (c) gross: $5,784,744
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $954,259
- IRS 990 total community benefit: $24,883,527 (4.7% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $7,431,212
- CMS S-10 line 23 col 1 (uninsured): $5,989,805
- CMS S-10 line 23 col 2 (insured): $1,441,407
- CMS S-10 line 30 (uncompensated care): $10,545,676
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled with audit
- Difference (CMS − IRS): +$1,646,468 (22% of larger)
- Total expenses (IRS 990): $531,502,585
- Total operating expenses (CMS G-3): $520,405,188
- Home-county CDC SVI (2022): 63rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/350867958/202313199349303651/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=150089)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=350867958)

## Other ranked hospitals in Indiana

- [Parkview Hospital](https://troveproject.com/hospitals/parkview-hospital/index.md) (Fort Wayne): IRS $13.8M, CMS $23.8M
- [Ascension St. Vincent Hospital](https://troveproject.com/hospitals/ascension-st-vincent-hospital/index.md) (Indianapolis): IRS $17.8M, CMS $22.8M
- [Deaconess Hospital](https://troveproject.com/hospitals/deaconess-hospital/index.md) (Evansville): IRS $14.1M, CMS $18.3M
- [Memorial Hospital Of South Bend  Inc](https://troveproject.com/hospitals/memorial-hospital-of-south-bend-inc/index.md) (South Bend): IRS $1.3M, CMS $4.2M
- [Ascension St. Vincent Evansville](https://troveproject.com/hospitals/ascension-st-vincent-evansville/index.md) (Evansville): IRS $5.5M, CMS $8.1M
- [Ascension St. Vincent Anderson](https://troveproject.com/hospitals/ascension-st-vincent-anderson/index.md) (Anderson): IRS $2.8M, CMS $4.0M
- [Ascension St. Vincent Carmel](https://troveproject.com/hospitals/ascension-st-vincent-carmel/index.md) (Carmel): IRS $1.3M, CMS $2.4M
- [Marion General Hospital](https://troveproject.com/hospitals/marion-general-hospital/index.md) (Marion): IRS $3.5M, CMS $4.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '350867958';
```

Page: https://troveproject.com/hospitals/ball-memorial-hospital/ (updated 2026-12-10). All Indiana hospitals: https://troveproject.com/hospitals/indiana/. Not medical, legal, or financial advice.
