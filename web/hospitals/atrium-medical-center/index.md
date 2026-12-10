# Atrium Medical Center charity care (Franklin, Ohio, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Atrium Medical Center in Franklin, OH reported $1.5M ($1,525,000) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.5M ($1,528,175) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $3K larger than the IRS Schedule H figure (0% of the larger figure).

On IRS Schedule H line 7a, Atrium Medical Center reported $3,785,000 in gross expense (column c) minus $2,260,000 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,094,606 for uninsured patients (column 1) and $433,569 for insured patients (column 2).

The cost report also shows $2,463,183 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Atrium Medical Center
- Location: Franklin, Ohio
- EIN (IRS): 31-1079309
- CCN (CMS): 360076
- Ranked index position: #484 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,525,000
- IRS 990 Sch. H line 7a (c) gross: $3,785,000
- IRS 990 Sch. H line 7a (d) offset: $2,260,000
- IRS 990 Sch. H line 7b Medicaid (net): $23,413,000
- IRS 990 total community benefit: $34,806,000 (15.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,528,175
- CMS S-10 line 23 col 1 (uninsured): $1,094,606
- CMS S-10 line 23 col 2 (insured): $433,569
- CMS S-10 line 5 (DSH / provider tax): $2,463,183
- CMS S-10 line 30 (uncompensated care): $6,319,971
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$3,175 (0% of larger)
- Total expenses (IRS 990): $227,482,487
- Total operating expenses (CMS G-3): $224,097,025
- Home-county CDC SVI (2022): 5th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/311079309/202333189349311168/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=360076)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=311079309)

## Other ranked hospitals in Ohio

- [Kettering Health Dayton](https://troveproject.com/hospitals/kettering-health-dayton/index.md) (Dayton): IRS $4.4M, CMS $13.7M
- [Genesis Healthcare System](https://troveproject.com/hospitals/genesis-healthcare-system/index.md) (Zanesville): IRS $1.2M, CMS $5.7M
- [Fort Hamilton Hospital](https://troveproject.com/hospitals/fort-hamilton-hospital/index.md) (Hamilton): IRS $1.9M, CMS $5.1M
- [Soin Medical Center](https://troveproject.com/hospitals/soin-medical-center/index.md) (Beavercreek): IRS $2.1M, CMS $5.3M
- [Southern Ohio Medical Center](https://troveproject.com/hospitals/southern-ohio-medical-center/index.md) (Portsmouth): IRS $3.7M, CMS $2.3M
- [Miami Valley Hospital](https://troveproject.com/hospitals/miami-valley-hospital/index.md) (Dayton): IRS $6.5M, CMS $7.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '311079309';
```

Page: https://troveproject.com/hospitals/atrium-medical-center/ (updated 2026-12-10). All Ohio hospitals: https://troveproject.com/hospitals/ohio/. Not medical, legal, or financial advice.
