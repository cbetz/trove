# Grossmont Hospital charity care (La Mesa, California, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Grossmont Hospital in La Mesa, CA reported $6.0M ($6,004,276) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $15.3M ($15,284,443) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $9.3M larger than the IRS Schedule H figure (61% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,907,941 for uninsured patients (column 1) and $8,376,502 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Grossmont Hospital
- Location: La Mesa, California
- EIN (IRS): 33-0449527
- CCN (CMS): 050026
- Ranked index position: #45 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,004,276
- IRS 990 Sch. H line 7a (c) gross: $6,004,276
- IRS 990 Sch. H line 7b Medicaid (net): $16,272,241
- IRS 990 total community benefit: $49,021,768 (5.1% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $15,284,443
- CMS S-10 line 23 col 1 (uninsured): $6,907,941
- CMS S-10 line 23 col 2 (insured): $8,376,502
- CMS S-10 line 30 (uncompensated care): $19,968,153
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$9,280,167 (61% of larger)
- Total expenses (IRS 990): $961,958,701
- Total operating expenses (CMS G-3): $957,884,955
- Home-county CDC SVI (2022): 71st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/330449527/202412289349302956/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=050026)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=330449527)

## Other ranked hospitals in California

- [Northbay Hospital Group](https://troveproject.com/hospitals/northbay-hospital-group/index.md) (Fairfield): IRS $30.0M, CMS $6.7M
- [Martin Luther King Community Hosp](https://troveproject.com/hospitals/martin-luther-king-community-hosp/index.md) (Los Angeles): IRS $31.1M, CMS $15.6M
- [Sharp Memorial Hospital](https://troveproject.com/hospitals/sharp-memorial-hospital/index.md) (San Diego): IRS $6.6M, CMS $16.9M
- [Stanford Health Care Tri-Valley](https://troveproject.com/hospitals/stanford-health-care-tri-valley/index.md) (Pleasanton): IRS $2.0M, CMS $10.4M
- [Oroville Hospital](https://troveproject.com/hospitals/oroville-hospital/index.md) (Oroville): IRS $8.8M, CMS $1.1M
- [Cedars-Sinai Medical Center](https://troveproject.com/hospitals/cedars-sinai-medical-center/index.md) (Los Angeles): IRS $37.6M, CMS $29.9M
- [Santa Barbara Cottage Hospital](https://troveproject.com/hospitals/santa-barbara-cottage-hospital/index.md) (Santa Barbara): IRS $14.3M, CMS $7.4M
- [Adventist Health Hanford](https://troveproject.com/hospitals/adventist-health-hanford/index.md) (Hanford): IRS $1.5M, CMS $7.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '330449527';
```

Page: https://troveproject.com/hospitals/grossmont-hospital/ (updated 2026-12-10). All California hospitals: https://troveproject.com/hospitals/california/. Not medical, legal, or financial advice.
