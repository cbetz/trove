# Nanticoke Memorial Hospital charity care (Seaford, Delaware, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Nanticoke Memorial Hospital in Seaford, DE reported $1.5M ($1,513,264) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.4M ($2,445,343) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $932K larger than the IRS Schedule H figure (38% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $628,405 for uninsured patients (column 1) and $1,816,938 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Nanticoke Memorial Hospital
- Location: Seaford, Delaware
- EIN (IRS): 51-0069243
- CCN (CMS): 080006
- Ranked index position: #316 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,513,264
- IRS 990 Sch. H line 7a (c) gross: $1,513,264
- IRS 990 Sch. H line 7b Medicaid (net): $8,107,624
- IRS 990 total community benefit: $14,306,118 (8.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $2,445,343
- CMS S-10 line 23 col 1 (uninsured): $628,405
- CMS S-10 line 23 col 2 (insured): $1,816,938
- CMS S-10 line 30 (uncompensated care): $3,022,477
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$932,079 (38% of larger)
- Total expenses (IRS 990): $164,103,378
- Total operating expenses (CMS G-3): $164,628,107
- Home-county CDC SVI (2022): 52nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/510069243/202500439349300005/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=080006)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=510069243)

## Other ranked hospitals in Delaware

- [Christiana Care Health System](https://troveproject.com/hospitals/christiana-care-health-system/index.md) (Wilmington): IRS $16.0M, CMS $23.5M
- [Beebe Medical Center](https://troveproject.com/hospitals/beebe-medical-center/index.md) (Lewes): IRS $4.3M, CMS $4.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '510069243';
```

Page: https://troveproject.com/hospitals/nanticoke-memorial-hospital/ (updated 2026-12-10). All Delaware hospitals: https://troveproject.com/hospitals/delaware/. Not medical, legal, or financial advice.
