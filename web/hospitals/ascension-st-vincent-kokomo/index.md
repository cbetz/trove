# Ascension St. Vincent Kokomo charity care (Kokomo, Indiana, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Ascension St. Vincent Kokomo in Kokomo, IN reported $1.5M ($1,452,030) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.4M ($2,400,884) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $949K larger than the IRS Schedule H figure (40% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,332,688 for uninsured patients (column 1) and $1,068,196 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ascension St. Vincent Kokomo
- Location: Kokomo, Indiana
- EIN (IRS): 35-0992717
- CCN (CMS): 150010
- Ranked index position: #314 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,452,030
- IRS 990 Sch. H line 7a (c) gross: $1,452,030
- IRS 990 Sch. H line 7b Medicaid (net): $12,989,358
- IRS 990 total community benefit: $15,348,415 (9.6% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $2,400,884
- CMS S-10 line 23 col 1 (uninsured): $1,332,688
- CMS S-10 line 23 col 2 (insured): $1,068,196
- CMS S-10 line 30 (uncompensated care): $3,439,014
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$948,854 (40% of larger)
- Total expenses (IRS 990): $159,290,910
- Total operating expenses (CMS G-3): $154,363,526
- Home-county CDC SVI (2022): 45th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/350992717/202431319349304508/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=150010)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=350992717)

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
WHERE ein = '350992717';
```

Page: https://troveproject.com/hospitals/ascension-st-vincent-kokomo/ (updated 2026-12-10). All Indiana hospitals: https://troveproject.com/hospitals/indiana/. Not medical, legal, or financial advice.
