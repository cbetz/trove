# Union Hospital Of Cecil County charity care (Elkton, Maryland, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Union Hospital Of Cecil County in Elkton, MD reported $1.3M ($1,274,789) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.2M ($1,155,274) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $120K larger than the CMS Worksheet S-10 figure (9% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,155,274 for uninsured patients (column 1) and not reported for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Union Hospital Of Cecil County
- Location: Elkton, Maryland
- EIN (IRS): 52-0607945
- CCN (CMS): 210032
- Ranked index position: #460 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,274,789
- IRS 990 Sch. H line 7a (c) gross: $1,274,789
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 total community benefit: $13,477,249 (7.0% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,155,274
- CMS S-10 line 23 col 1 (uninsured): $1,155,274
- CMS S-10 line 30 (uncompensated care): $6,554,689
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$119,515 (9% of larger)
- Total expenses (IRS 990): $192,419,807
- Total operating expenses (CMS G-3): $192,602,243
- Home-county CDC SVI (2022): 32nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/520607945/202401369349315900/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=210032)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=520607945)

## Other ranked hospitals in Maryland

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-md/index.md) (Baltimore): IRS $25.5M, CMS $19.9M
- [Tidalhealth Peninsula Regional Inc](https://troveproject.com/hospitals/tidalhealth-peninsula-regional-inc/index.md) (Salisbury): IRS $10.4M, CMS $5.1M
- [Medstar Franklin Square Medical Ctr](https://troveproject.com/hospitals/medstar-franklin-square-medical-ctr/index.md) (Baltimore): IRS $13.4M, CMS $11.0M
- [Medstar Union Memorial Hospital](https://troveproject.com/hospitals/medstar-union-memorial-hospital/index.md) (Baltimore): IRS $9.4M, CMS $7.4M
- [Medstar Southern Maryland Hospital C](https://troveproject.com/hospitals/medstar-southern-maryland-hospital-c/index.md) (Clinton): IRS $8.6M, CMS $6.8M
- [Good Samaritan Hospital](https://troveproject.com/hospitals/good-samaritan-hospital-md/index.md) (Baltimore): IRS $8.0M, CMS $6.5M
- [St. Marys Hospital](https://troveproject.com/hospitals/st-marys-hospital/index.md) (Leonardtown): IRS $4.8M, CMS $3.8M
- [Medstar Harbor Hospital](https://troveproject.com/hospitals/medstar-harbor-hospital/index.md) (Baltimore): IRS $6.3M, CMS $5.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '520607945';
```

Page: https://troveproject.com/hospitals/union-hospital-of-cecil-county/ (updated 2026-12-10). All Maryland hospitals: https://troveproject.com/hospitals/maryland/. Not medical, legal, or financial advice.
