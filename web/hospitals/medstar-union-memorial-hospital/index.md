# Medstar Union Memorial Hospital charity care (Baltimore, Maryland, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Medstar Union Memorial Hospital in Baltimore, MD reported $9.4M ($9,440,316) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.4M ($7,435,572) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $2.0M larger than the CMS Worksheet S-10 figure (21% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,170,676 for uninsured patients (column 1) and $5,264,896 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Medstar Union Memorial Hospital
- Location: Baltimore, Maryland
- EIN (IRS): 52-0591685
- CCN (CMS): 210024
- Ranked index position: #209 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $9,440,316
- IRS 990 Sch. H line 7a (c) gross: $9,440,316
- IRS 990 total community benefit: $45,849,563 (10.3% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $7,435,572
- CMS S-10 line 23 col 1 (uninsured): $2,170,676
- CMS S-10 line 23 col 2 (insured): $5,264,896
- CMS S-10 line 30 (uncompensated care): $11,265,240
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$2,004,744 (21% of larger)
- Total expenses (IRS 990): $444,743,707
- Total operating expenses (CMS G-3): $444,742,015
- Home-county CDC SVI (2022): 86th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/520591685/202441289349301404/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=210024)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=520591685)

## Other ranked hospitals in Maryland

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-md/index.md) (Baltimore): IRS $25.5M, CMS $19.9M
- [Tidalhealth Peninsula Regional Inc](https://troveproject.com/hospitals/tidalhealth-peninsula-regional-inc/index.md) (Salisbury): IRS $10.4M, CMS $5.1M
- [Medstar Franklin Square Medical Ctr](https://troveproject.com/hospitals/medstar-franklin-square-medical-ctr/index.md) (Baltimore): IRS $13.4M, CMS $11.0M
- [Medstar Southern Maryland Hospital C](https://troveproject.com/hospitals/medstar-southern-maryland-hospital-c/index.md) (Clinton): IRS $8.6M, CMS $6.8M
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
WHERE ein = '520591685';
```

Page: https://troveproject.com/hospitals/medstar-union-memorial-hospital/ (updated 2026-12-10). All Maryland hospitals: https://troveproject.com/hospitals/maryland/. Not medical, legal, or financial advice.
