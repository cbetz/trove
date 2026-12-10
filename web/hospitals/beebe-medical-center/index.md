# Beebe Medical Center charity care (Lewes, Delaware, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Beebe Medical Center in Lewes, DE reported $4.3M ($4,345,185) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.0M ($4,029,146) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $316K larger than the CMS Worksheet S-10 figure (7% of the larger figure).

On IRS Schedule H line 7a, Beebe Medical Center reported $14,026,818 in gross expense (column c) minus $9,681,633 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $3,720,496 for uninsured patients (column 1) and $308,650 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Beebe Medical Center
- Location: Lewes, Delaware
- EIN (IRS): 51-0067938
- CCN (CMS): 080007
- Ranked index position: #416 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,345,185
- IRS 990 Sch. H line 7a (c) gross: $14,026,818
- IRS 990 Sch. H line 7a (d) offset: $9,681,633
- IRS 990 Sch. H line 7b Medicaid (net): $3,499,601
- IRS 990 total community benefit: $45,195,063 (7.9% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $4,029,146
- CMS S-10 line 23 col 1 (uninsured): $3,720,496
- CMS S-10 line 23 col 2 (insured): $308,650
- CMS S-10 line 30 (uncompensated care): $9,141,509
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled with audit
- Difference (CMS − IRS): −$316,039 (7% of larger)
- Total expenses (IRS 990): $573,348,251
- Total operating expenses (CMS G-3): $554,499,307
- Home-county CDC SVI (2022): 52nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/510067938/202441369349308614/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=080007)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=510067938)

## Other ranked hospitals in Delaware

- [Christiana Care Health System](https://troveproject.com/hospitals/christiana-care-health-system/index.md) (Wilmington): IRS $16.0M, CMS $23.5M
- [Nanticoke Memorial Hospital](https://troveproject.com/hospitals/nanticoke-memorial-hospital/index.md) (Seaford): IRS $1.5M, CMS $2.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '510067938';
```

Page: https://troveproject.com/hospitals/beebe-medical-center/ (updated 2026-12-10). All Delaware hospitals: https://troveproject.com/hospitals/delaware/. Not medical, legal, or financial advice.
