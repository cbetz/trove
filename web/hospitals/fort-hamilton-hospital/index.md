# Fort Hamilton Hospital charity care (Hamilton, Ohio, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Fort Hamilton Hospital in Hamilton, OH reported $1.9M ($1,857,348) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.1M ($5,108,149) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $3.3M larger than the IRS Schedule H figure (64% of the larger figure).

On IRS Schedule H line 7a, Fort Hamilton Hospital reported $3,779,111 in gross expense (column c) minus $1,921,763 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $3,071,276 for uninsured patients (column 1) and $2,036,873 for insured patients (column 2).

The cost report also shows $4,641,357 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Fort Hamilton Hospital
- Location: Hamilton, Ohio
- EIN (IRS): 31-0536662
- CCN (CMS): 360132
- Ranked index position: #150 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,857,348
- IRS 990 Sch. H line 7a (c) gross: $3,779,111
- IRS 990 Sch. H line 7a (d) offset: $1,921,763
- IRS 990 Sch. H line 7b Medicaid (net): $24,240,937
- IRS 990 total community benefit: $28,282,555 (15.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,108,149
- CMS S-10 line 23 col 1 (uninsured): $3,071,276
- CMS S-10 line 23 col 2 (insured): $2,036,873
- CMS S-10 line 5 (DSH / provider tax): $4,641,357
- CMS S-10 line 30 (uncompensated care): $6,928,147
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$3,250,801 (64% of larger)
- Total expenses (IRS 990): $181,686,721
- Total operating expenses (CMS G-3): $181,575,310
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/310536662/202313199349307936/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=360132)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=310536662)

## Other ranked hospitals in Ohio

- [Kettering Health Dayton](https://troveproject.com/hospitals/kettering-health-dayton/index.md) (Dayton): IRS $4.4M, CMS $13.7M
- [Genesis Healthcare System](https://troveproject.com/hospitals/genesis-healthcare-system/index.md) (Zanesville): IRS $1.2M, CMS $5.7M
- [Soin Medical Center](https://troveproject.com/hospitals/soin-medical-center/index.md) (Beavercreek): IRS $2.1M, CMS $5.3M
- [Southern Ohio Medical Center](https://troveproject.com/hospitals/southern-ohio-medical-center/index.md) (Portsmouth): IRS $3.7M, CMS $2.3M
- [Miami Valley Hospital](https://troveproject.com/hospitals/miami-valley-hospital/index.md) (Dayton): IRS $6.5M, CMS $7.5M
- [Atrium Medical Center](https://troveproject.com/hospitals/atrium-medical-center/index.md) (Franklin): IRS $1.5M, CMS $1.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '310536662';
```

Page: https://troveproject.com/hospitals/fort-hamilton-hospital/ (updated 2026-12-10). All Ohio hospitals: https://troveproject.com/hospitals/ohio/. Not medical, legal, or financial advice.
