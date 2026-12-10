# Roper St. Francis Mt Pleasant Hospit charity care (Mt Pleasant, South Carolina, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Roper St. Francis Mt Pleasant Hospit in Mt Pleasant, SC reported $2.4M ($2,373,031) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.2M ($3,241,025) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $868K larger than the IRS Schedule H figure (27% of the larger figure).

On IRS Schedule H line 7a, Roper St. Francis Mt Pleasant Hospit reported $3,327,067 in gross expense (column c) minus $954,036 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,436,328 for uninsured patients (column 1) and $1,804,697 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Roper St. Francis Mt Pleasant Hospit
- Location: Mt Pleasant, South Carolina
- EIN (IRS): 57-0360499
- CCN (CMS): 420104
- Ranked index position: #325 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,373,031
- IRS 990 Sch. H line 7a (c) gross: $3,327,067
- IRS 990 Sch. H line 7a (d) offset: $954,036
- IRS 990 Sch. H line 7b Medicaid (net): $829,689
- IRS 990 total community benefit: $3,262,471 (3.4% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,241,025
- CMS S-10 line 23 col 1 (uninsured): $1,436,328
- CMS S-10 line 23 col 2 (insured): $1,804,697
- CMS S-10 line 30 (uncompensated care): $4,991,895
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$867,994 (27% of larger)
- Total expenses (IRS 990): $96,337,515
- Total operating expenses (CMS G-3): $96,664,035
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/570360499/202343149349304909/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=420104)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=570360499)

## Other ranked hospitals in South Carolina

- [Bon Secours St. Francis Xavier Hospi](https://troveproject.com/hospitals/bon-secours-st-francis-xavier-hospi/index.md) (Charleston): IRS $10.1M, CMS $15.1M
- [Roper Hospital  Inc.](https://troveproject.com/hospitals/roper-hospital-inc/index.md) (Charleston): IRS $15.7M, CMS $20.6M
- [Roper St. Francis Hospital-Berkeley](https://troveproject.com/hospitals/roper-st-francis-hospital-berkeley/index.md) (Summerville): IRS $2.4M, CMS $5.3M
- [Conway Hospital](https://troveproject.com/hospitals/conway-hospital/index.md) (Conway): IRS $11.2M, CMS $8.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '570360499';
```

Page: https://troveproject.com/hospitals/roper-st-francis-mt-pleasant-hospit/ (updated 2026-12-10). All South Carolina hospitals: https://troveproject.com/hospitals/south-carolina/. Not medical, legal, or financial advice.
