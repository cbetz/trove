# Oroville Hospital charity care (Oroville, California, TY2022)

For tax year 2022 (fiscal period ending 2023-11-30), Oroville Hospital in Oroville, CA reported $8.8M ($8,772,009) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.1M ($1,108,943) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $7.7M larger than the CMS Worksheet S-10 figure (87% of the larger figure).

On IRS Schedule H line 7a, Oroville Hospital reported $9,027,670 in gross expense (column c) minus $255,661 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,108,038 for uninsured patients (column 1) and $905 for insured patients (column 2).

The cost report also shows $3,117,917 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Oroville Hospital
- Location: Oroville, California
- EIN (IRS): 94-1634554
- CCN (CMS): 050030
- Ranked index position: #63 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,772,009
- IRS 990 Sch. H line 7a (c) gross: $9,027,670
- IRS 990 Sch. H line 7a (d) offset: $255,661
- IRS 990 Sch. H line 7b Medicaid (net): $14,390,066
- IRS 990 total community benefit: $25,182,120 (6.5% of 990 expenses)
- IRS 990 tax period: 2022-12-01 to 2023-11-30
- CMS S-10 line 23 col 3 (total): $1,108,943
- CMS S-10 line 23 col 1 (uninsured): $1,108,038
- CMS S-10 line 23 col 2 (insured): $905
- CMS S-10 line 5 (DSH / provider tax): $3,117,917
- CMS S-10 line 30 (uncompensated care): $1,242,209
- CMS cost report period: 2022-12-01 to 2023-11-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$7,663,066 (87% of larger)
- Total expenses (IRS 990): $385,563,163
- Total operating expenses (CMS G-3): $386,767,325
- Home-county CDC SVI (2022): 82nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/941634554/202402859349301695/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=050030)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=941634554)

## Other ranked hospitals in California

- [Northbay Hospital Group](https://troveproject.com/hospitals/northbay-hospital-group/index.md) (Fairfield): IRS $30.0M, CMS $6.7M
- [Martin Luther King Community Hosp](https://troveproject.com/hospitals/martin-luther-king-community-hosp/index.md) (Los Angeles): IRS $31.1M, CMS $15.6M
- [Sharp Memorial Hospital](https://troveproject.com/hospitals/sharp-memorial-hospital/index.md) (San Diego): IRS $6.6M, CMS $16.9M
- [Grossmont Hospital](https://troveproject.com/hospitals/grossmont-hospital/index.md) (La Mesa): IRS $6.0M, CMS $15.3M
- [Stanford Health Care Tri-Valley](https://troveproject.com/hospitals/stanford-health-care-tri-valley/index.md) (Pleasanton): IRS $2.0M, CMS $10.4M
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
WHERE ein = '941634554';
```

Page: https://troveproject.com/hospitals/oroville-hospital/ (updated 2026-12-10). All California hospitals: https://troveproject.com/hospitals/california/. Not medical, legal, or financial advice.
