# Bozeman Deaconess Health Services charity care (Bozeman, Montana, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Bozeman Deaconess Health Services in Bozeman, MT reported $5.8M ($5,785,375) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.9M ($6,945,024) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.2M larger than the IRS Schedule H figure (17% of the larger figure).

On IRS Schedule H line 7a, Bozeman Deaconess Health Services reported $9,313,534 in gross expense (column c) minus $3,528,159 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $4,309,792 for uninsured patients (column 1) and $2,635,232 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Bozeman Deaconess Health Services
- Location: Bozeman, Montana
- EIN (IRS): 47-4717998
- CCN (CMS): 270057
- Ranked index position: #291 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,785,375
- IRS 990 Sch. H line 7a (c) gross: $9,313,534
- IRS 990 Sch. H line 7a (d) offset: $3,528,159
- IRS 990 Sch. H line 7b Medicaid (net): $6,518,257
- IRS 990 total community benefit: $35,084,634 (8.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $6,945,024
- CMS S-10 line 23 col 1 (uninsured): $4,309,792
- CMS S-10 line 23 col 2 (insured): $2,635,232
- CMS S-10 line 30 (uncompensated care): $10,205,903
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: reopened
- Difference (CMS − IRS): +$1,159,649 (17% of larger)
- Total expenses (IRS 990): $437,301,024
- Total operating expenses (CMS G-3): $447,198,875
- Home-county CDC SVI (2022): 8th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/474717998/202323199349308702/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=270057)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=474717998)

## Other ranked hospitals in Montana

- [Holy Rosary Healthcare](https://troveproject.com/hospitals/holy-rosary-healthcare/index.md) (Miles City): IRS $1.3M, CMS $1.7M
- [St. Peters Hospital](https://troveproject.com/hospitals/st-peters-hospital-mt/index.md) (Helena): IRS $5.2M, CMS $5.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '474717998';
```

Page: https://troveproject.com/hospitals/bozeman-deaconess-health-services/ (updated 2026-12-10). All Montana hospitals: https://troveproject.com/hospitals/montana/. Not medical, legal, or financial advice.
