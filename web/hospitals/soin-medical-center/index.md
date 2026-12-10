# Soin Medical Center charity care (Beavercreek, Ohio, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Soin Medical Center in Beavercreek, OH reported $2.1M ($2,105,183) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.3M ($5,273,366) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $3.2M larger than the IRS Schedule H figure (60% of the larger figure).

On IRS Schedule H line 7a, Soin Medical Center reported $3,974,374 in gross expense (column c) minus $1,869,191 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $2,917,373 for uninsured patients (column 1) and $2,355,993 for insured patients (column 2).

The cost report also shows $5,794,694 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Soin Medical Center
- Location: Beavercreek, Ohio
- EIN (IRS): 27-0712680
- CCN (CMS): 360360
- Ranked index position: #155 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,105,183
- IRS 990 Sch. H line 7a (c) gross: $3,974,374
- IRS 990 Sch. H line 7a (d) offset: $1,869,191
- IRS 990 Sch. H line 7b Medicaid (net): $29,314,957
- IRS 990 total community benefit: $35,487,047 (13.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,273,366
- CMS S-10 line 23 col 1 (uninsured): $2,917,373
- CMS S-10 line 23 col 2 (insured): $2,355,993
- CMS S-10 line 5 (DSH / provider tax): $5,794,694
- CMS S-10 line 30 (uncompensated care): $7,099,435
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$3,168,183 (60% of larger)
- Total expenses (IRS 990): $260,307,158
- Total operating expenses (CMS G-3): $259,518,215
- Home-county CDC SVI (2022): 17th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/270712680/202323199349307592/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=360360)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=270712680)

## Other ranked hospitals in Ohio

- [Kettering Health Dayton](https://troveproject.com/hospitals/kettering-health-dayton/index.md) (Dayton): IRS $4.4M, CMS $13.7M
- [Genesis Healthcare System](https://troveproject.com/hospitals/genesis-healthcare-system/index.md) (Zanesville): IRS $1.2M, CMS $5.7M
- [Fort Hamilton Hospital](https://troveproject.com/hospitals/fort-hamilton-hospital/index.md) (Hamilton): IRS $1.9M, CMS $5.1M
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
WHERE ein = '270712680';
```

Page: https://troveproject.com/hospitals/soin-medical-center/ (updated 2026-12-10). All Ohio hospitals: https://troveproject.com/hospitals/ohio/. Not medical, legal, or financial advice.
