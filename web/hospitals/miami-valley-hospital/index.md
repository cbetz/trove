# Miami Valley Hospital charity care (Dayton, Ohio, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Miami Valley Hospital in Dayton, OH reported $6.5M ($6,508,000) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.5M ($7,504,721) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $997K larger than the IRS Schedule H figure (13% of the larger figure).

On IRS Schedule H line 7a, Miami Valley Hospital reported $20,352,000 in gross expense (column c) minus $13,844,000 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $5,295,135 for uninsured patients (column 1) and $2,209,586 for insured patients (column 2).

The cost report also shows $15,294,964 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Miami Valley Hospital
- Location: Dayton, Ohio
- EIN (IRS): 31-0537504
- CCN (CMS): 360051
- Ranked index position: #307 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,508,000
- IRS 990 Sch. H line 7a (c) gross: $20,352,000
- IRS 990 Sch. H line 7a (d) offset: $13,844,000
- IRS 990 Sch. H line 7b Medicaid (net): $139,950,000
- IRS 990 total community benefit: $191,849,000 (16.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $7,504,721
- CMS S-10 line 23 col 1 (uninsured): $5,295,135
- CMS S-10 line 23 col 2 (insured): $2,209,586
- CMS S-10 line 5 (DSH / provider tax): $15,294,964
- CMS S-10 line 30 (uncompensated care): $28,328,976
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled with audit
- Difference (CMS − IRS): +$996,721 (13% of larger)
- Total expenses (IRS 990): $1,157,771,539
- Total operating expenses (CMS G-3): $1,160,726,366
- Home-county CDC SVI (2022): 69th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/310537504/202313189349313781/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=360051)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=310537504)

## Other ranked hospitals in Ohio

- [Kettering Health Dayton](https://troveproject.com/hospitals/kettering-health-dayton/index.md) (Dayton): IRS $4.4M, CMS $13.7M
- [Genesis Healthcare System](https://troveproject.com/hospitals/genesis-healthcare-system/index.md) (Zanesville): IRS $1.2M, CMS $5.7M
- [Fort Hamilton Hospital](https://troveproject.com/hospitals/fort-hamilton-hospital/index.md) (Hamilton): IRS $1.9M, CMS $5.1M
- [Soin Medical Center](https://troveproject.com/hospitals/soin-medical-center/index.md) (Beavercreek): IRS $2.1M, CMS $5.3M
- [Southern Ohio Medical Center](https://troveproject.com/hospitals/southern-ohio-medical-center/index.md) (Portsmouth): IRS $3.7M, CMS $2.3M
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
WHERE ein = '310537504';
```

Page: https://troveproject.com/hospitals/miami-valley-hospital/ (updated 2026-12-10). All Ohio hospitals: https://troveproject.com/hospitals/ohio/. Not medical, legal, or financial advice.
