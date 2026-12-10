# Iu Health West Hospital charity care (Avon, Indiana, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Iu Health West Hospital in Avon, IN reported $3.9M ($3,898,240) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.8M ($4,798,521) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $900K larger than the IRS Schedule H figure (19% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,046,321 for uninsured patients (column 1) and $752,200 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Iu Health West Hospital
- Location: Avon, Indiana
- EIN (IRS): 35-1814660
- CCN (CMS): 150158
- Ranked index position: #321 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,898,240
- IRS 990 Sch. H line 7a (c) gross: $3,898,240
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $13,072,720
- IRS 990 total community benefit: $20,732,622 (7.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $4,798,521
- CMS S-10 line 23 col 1 (uninsured): $4,046,321
- CMS S-10 line 23 col 2 (insured): $752,200
- CMS S-10 line 30 (uncompensated care): $7,786,343
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$900,281 (19% of larger)
- Total expenses (IRS 990): $272,127,683
- Total operating expenses (CMS G-3): $262,574,437
- Home-county CDC SVI (2022): 9th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/351814660/202303189349316330/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=150158)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=351814660)

## Other ranked hospitals in Indiana

- [Parkview Hospital](https://troveproject.com/hospitals/parkview-hospital/index.md) (Fort Wayne): IRS $13.8M, CMS $23.8M
- [Ascension St. Vincent Hospital](https://troveproject.com/hospitals/ascension-st-vincent-hospital/index.md) (Indianapolis): IRS $17.8M, CMS $22.8M
- [Deaconess Hospital](https://troveproject.com/hospitals/deaconess-hospital/index.md) (Evansville): IRS $14.1M, CMS $18.3M
- [Memorial Hospital Of South Bend  Inc](https://troveproject.com/hospitals/memorial-hospital-of-south-bend-inc/index.md) (South Bend): IRS $1.3M, CMS $4.2M
- [Ascension St. Vincent Evansville](https://troveproject.com/hospitals/ascension-st-vincent-evansville/index.md) (Evansville): IRS $5.5M, CMS $8.1M
- [Ball Memorial Hospital](https://troveproject.com/hospitals/ball-memorial-hospital/index.md) (Muncie): IRS $5.8M, CMS $7.4M
- [Ascension St. Vincent Anderson](https://troveproject.com/hospitals/ascension-st-vincent-anderson/index.md) (Anderson): IRS $2.8M, CMS $4.0M
- [Ascension St. Vincent Carmel](https://troveproject.com/hospitals/ascension-st-vincent-carmel/index.md) (Carmel): IRS $1.3M, CMS $2.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '351814660';
```

Page: https://troveproject.com/hospitals/iu-health-west-hospital/ (updated 2026-12-10). All Indiana hospitals: https://troveproject.com/hospitals/indiana/. Not medical, legal, or financial advice.
