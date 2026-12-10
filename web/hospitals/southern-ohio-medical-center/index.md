# Southern Ohio Medical Center charity care (Portsmouth, Ohio, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Southern Ohio Medical Center in Portsmouth, OH reported $3.7M ($3,720,187) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.3M ($2,307,045) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.4M larger than the CMS Worksheet S-10 figure (38% of the larger figure).

On IRS Schedule H line 7a, Southern Ohio Medical Center reported $7,760,757 in gross expense (column c) minus $4,040,570 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $562,255 for uninsured patients (column 1) and $1,744,790 for insured patients (column 2).

The cost report also shows $12,077,894 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Southern Ohio Medical Center
- Location: Portsmouth, Ohio
- EIN (IRS): 31-0678022
- CCN (CMS): 360008
- Ranked index position: #265 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,720,187
- IRS 990 Sch. H line 7a (c) gross: $7,760,757
- IRS 990 Sch. H line 7a (d) offset: $4,040,570
- IRS 990 Sch. H line 7b Medicaid (net): $9,002,851
- IRS 990 total community benefit: $68,799,291 (14.8% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $2,307,045
- CMS S-10 line 23 col 1 (uninsured): $562,255
- CMS S-10 line 23 col 2 (insured): $1,744,790
- CMS S-10 line 5 (DSH / provider tax): $12,077,894
- CMS S-10 line 30 (uncompensated care): $4,377,294
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$1,413,142 (38% of larger)
- Total expenses (IRS 990): $463,374,221
- Total operating expenses (CMS G-3): $444,984,582
- Home-county CDC SVI (2022): 75th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/310678022/202441349349308804/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=360008)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=310678022)

## Other ranked hospitals in Ohio

- [Kettering Health Dayton](https://troveproject.com/hospitals/kettering-health-dayton/index.md) (Dayton): IRS $4.4M, CMS $13.7M
- [Genesis Healthcare System](https://troveproject.com/hospitals/genesis-healthcare-system/index.md) (Zanesville): IRS $1.2M, CMS $5.7M
- [Fort Hamilton Hospital](https://troveproject.com/hospitals/fort-hamilton-hospital/index.md) (Hamilton): IRS $1.9M, CMS $5.1M
- [Soin Medical Center](https://troveproject.com/hospitals/soin-medical-center/index.md) (Beavercreek): IRS $2.1M, CMS $5.3M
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
WHERE ein = '310678022';
```

Page: https://troveproject.com/hospitals/southern-ohio-medical-center/ (updated 2026-12-10). All Ohio hospitals: https://troveproject.com/hospitals/ohio/. Not medical, legal, or financial advice.
