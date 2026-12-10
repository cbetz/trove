# Northbay Hospital Group charity care (Fairfield, California, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Northbay Hospital Group in Fairfield, CA reported $30.0M ($30,004,377) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.7M ($6,676,925) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $23.3M larger than the CMS Worksheet S-10 figure (78% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,663,809 for uninsured patients (column 1) and $13,116 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Northbay Hospital Group
- Location: Fairfield, California
- EIN (IRS): 94-1458282
- CCN (CMS): 050367
- Ranked index position: #10 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $30,004,377
- IRS 990 Sch. H line 7a (c) gross: $30,004,377
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $48,681,793
- IRS 990 total community benefit: $81,365,544 (11.1% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $6,676,925
- CMS S-10 line 23 col 1 (uninsured): $6,663,809
- CMS S-10 line 23 col 2 (insured): $13,116
- CMS S-10 line 30 (uncompensated care): $8,233,618
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$23,327,452 (78% of larger)
- Total expenses (IRS 990): $732,054,832
- Total operating expenses (CMS G-3): $731,837,731
- Home-county CDC SVI (2022): 62nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/941458282/202333189349308748/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=050367)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=941458282)

## Other ranked hospitals in California

- [Martin Luther King Community Hosp](https://troveproject.com/hospitals/martin-luther-king-community-hosp/index.md) (Los Angeles): IRS $31.1M, CMS $15.6M
- [Sharp Memorial Hospital](https://troveproject.com/hospitals/sharp-memorial-hospital/index.md) (San Diego): IRS $6.6M, CMS $16.9M
- [Grossmont Hospital](https://troveproject.com/hospitals/grossmont-hospital/index.md) (La Mesa): IRS $6.0M, CMS $15.3M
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
WHERE ein = '941458282';
```

Page: https://troveproject.com/hospitals/northbay-hospital-group/ (updated 2026-12-10). All California hospitals: https://troveproject.com/hospitals/california/. Not medical, legal, or financial advice.
