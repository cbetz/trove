# Christiana Care Health System charity care (Wilmington, Delaware, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Christiana Care Health System in Wilmington, DE reported $16.0M ($15,959,789) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $23.5M ($23,517,116) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $7.6M larger than the IRS Schedule H figure (32% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $8,729,942 for uninsured patients (column 1) and $14,787,174 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Christiana Care Health System
- Location: Wilmington, Delaware
- EIN (IRS): 51-0103684
- CCN (CMS): 080001
- Ranked index position: #66 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $15,959,789
- IRS 990 Sch. H line 7a (c) gross: $15,959,789
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $23,767,994
- IRS 990 total community benefit: $129,542,117 (5.0% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $23,517,116
- CMS S-10 line 23 col 1 (uninsured): $8,729,942
- CMS S-10 line 23 col 2 (insured): $14,787,174
- CMS S-10 line 30 (uncompensated care): $44,504,878
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$7,557,327 (32% of larger)
- Total expenses (IRS 990): $2,588,355,960
- Total operating expenses (CMS G-3): $2,592,117,405
- Home-county CDC SVI (2022): 51st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/510103684/202431739349300043/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=080001)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=510103684)

## Other ranked hospitals in Delaware

- [Nanticoke Memorial Hospital](https://troveproject.com/hospitals/nanticoke-memorial-hospital/index.md) (Seaford): IRS $1.5M, CMS $2.4M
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
WHERE ein = '510103684';
```

Page: https://troveproject.com/hospitals/christiana-care-health-system/ (updated 2026-12-10). All Delaware hospitals: https://troveproject.com/hospitals/delaware/. Not medical, legal, or financial advice.
