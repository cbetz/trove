# Medstar Southern Maryland Hospital C charity care (Clinton, Maryland, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Medstar Southern Maryland Hospital C in Clinton, MD reported $8.6M ($8,599,166) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.8M ($6,820,364) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.8M larger than the CMS Worksheet S-10 figure (21% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,915,978 for uninsured patients (column 1) and $3,904,386 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Medstar Southern Maryland Hospital C
- Location: Clinton, Maryland
- EIN (IRS): 46-0726303
- CCN (CMS): 210062
- Ranked index position: #228 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,599,166
- IRS 990 Sch. H line 7a (c) gross: $8,599,166
- IRS 990 total community benefit: $26,075,485 (8.5% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $6,820,364
- CMS S-10 line 23 col 1 (uninsured): $2,915,978
- CMS S-10 line 23 col 2 (insured): $3,904,386
- CMS S-10 line 30 (uncompensated care): $11,773,172
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,778,802 (21% of larger)
- Total expenses (IRS 990): $307,154,942
- Total operating expenses (CMS G-3): $307,135,472
- Home-county CDC SVI (2022): 82nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/460726303/202411289349301211/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=210062)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=460726303)

## Other ranked hospitals in Maryland

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-md/index.md) (Baltimore): IRS $25.5M, CMS $19.9M
- [Tidalhealth Peninsula Regional Inc](https://troveproject.com/hospitals/tidalhealth-peninsula-regional-inc/index.md) (Salisbury): IRS $10.4M, CMS $5.1M
- [Medstar Franklin Square Medical Ctr](https://troveproject.com/hospitals/medstar-franklin-square-medical-ctr/index.md) (Baltimore): IRS $13.4M, CMS $11.0M
- [Medstar Union Memorial Hospital](https://troveproject.com/hospitals/medstar-union-memorial-hospital/index.md) (Baltimore): IRS $9.4M, CMS $7.4M
- [Good Samaritan Hospital](https://troveproject.com/hospitals/good-samaritan-hospital-md/index.md) (Baltimore): IRS $8.0M, CMS $6.5M
- [St. Marys Hospital](https://troveproject.com/hospitals/st-marys-hospital/index.md) (Leonardtown): IRS $4.8M, CMS $3.8M
- [Medstar Harbor Hospital](https://troveproject.com/hospitals/medstar-harbor-hospital/index.md) (Baltimore): IRS $6.3M, CMS $5.8M
- [Medstar Montgomery Medical Center](https://troveproject.com/hospitals/medstar-montgomery-medical-center/index.md) (Olney): IRS $5.3M, CMS $5.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '460726303';
```

Page: https://troveproject.com/hospitals/medstar-southern-maryland-hospital-c/ (updated 2026-12-10). All Maryland hospitals: https://troveproject.com/hospitals/maryland/. Not medical, legal, or financial advice.
