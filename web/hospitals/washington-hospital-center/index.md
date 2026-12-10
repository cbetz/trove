# Washington Hospital Center charity care (Washington, District of Columbia, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Washington Hospital Center in Washington, DC reported $15.6M ($15,626,810) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $24.0M ($24,034,506) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $8.4M larger than the IRS Schedule H figure (35% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $9,607,120 for uninsured patients (column 1) and $14,427,386 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Washington Hospital Center
- Location: Washington, District of Columbia
- EIN (IRS): 52-1272129
- CCN (CMS): 090011
- Ranked index position: #53 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $15,626,810
- IRS 990 Sch. H line 7a (c) gross: $15,626,810
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $118,821,739 (7.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $24,034,506
- CMS S-10 line 23 col 1 (uninsured): $9,607,120
- CMS S-10 line 23 col 2 (insured): $14,427,386
- CMS S-10 line 30 (uncompensated care): $34,482,523
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled with audit
- Difference (CMS − IRS): +$8,407,696 (35% of larger)
- Total expenses (IRS 990): $1,550,322,730
- Total operating expenses (CMS G-3): $1,550,322,729
- Home-county CDC SVI (2022): 63rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/521272129/202441289349300134/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=090011)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=521272129)

## Other ranked hospitals in District of Columbia

- [Sibley Memorial Hospital](https://troveproject.com/hospitals/sibley-memorial-hospital/index.md) (Washington): IRS $3.9M, CMS $5.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '521272129';
```

Page: https://troveproject.com/hospitals/washington-hospital-center/ (updated 2026-12-10). All District of Columbia hospitals: https://troveproject.com/hospitals/district-of-columbia/. Not medical, legal, or financial advice.
