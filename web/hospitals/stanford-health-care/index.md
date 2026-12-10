# Stanford Health Care charity care (Stanford, California, TY2022)

For tax year 2022 (fiscal period ending 2023-08-31), Stanford Health Care in Stanford, CA reported $12.8M ($12,750,465) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $14.5M ($14,468,872) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.7M larger than the IRS Schedule H figure (12% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,469,618 for uninsured patients (column 1) and $7,999,254 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Stanford Health Care
- Location: Stanford, California
- EIN (IRS): 94-6174066
- CCN (CMS): 050441
- Ranked index position: #238 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $12,750,465
- IRS 990 Sch. H line 7a (c) gross: $12,750,465
- IRS 990 Sch. H line 7b Medicaid (net): $465,934,466
- IRS 990 total community benefit: $737,216,726 (11.2% of 990 expenses)
- IRS 990 tax period: 2022-09-01 to 2023-08-31
- CMS S-10 line 23 col 3 (total): $14,468,872
- CMS S-10 line 23 col 1 (uninsured): $6,469,618
- CMS S-10 line 23 col 2 (insured): $7,999,254
- CMS S-10 line 30 (uncompensated care): $21,731,714
- CMS cost report period: 2022-09-01 to 2023-08-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,718,407 (12% of larger)
- Total expenses (IRS 990): $6,584,068,268
- Total operating expenses (CMS G-3): $6,512,933,260
- Home-county CDC SVI (2022): 36th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/946174066/202401939349301010/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=050441)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=946174066)

## Other ranked hospitals in California

- [Northbay Hospital Group](https://troveproject.com/hospitals/northbay-hospital-group/index.md) (Fairfield): IRS $30.0M, CMS $6.7M
- [Martin Luther King Community Hosp](https://troveproject.com/hospitals/martin-luther-king-community-hosp/index.md) (Los Angeles): IRS $31.1M, CMS $15.6M
- [Sharp Memorial Hospital](https://troveproject.com/hospitals/sharp-memorial-hospital/index.md) (San Diego): IRS $6.6M, CMS $16.9M
- [Grossmont Hospital](https://troveproject.com/hospitals/grossmont-hospital/index.md) (La Mesa): IRS $6.0M, CMS $15.3M
- [Stanford Health Care Tri-Valley](https://troveproject.com/hospitals/stanford-health-care-tri-valley/index.md) (Pleasanton): IRS $2.0M, CMS $10.4M
- [Oroville Hospital](https://troveproject.com/hospitals/oroville-hospital/index.md) (Oroville): IRS $8.8M, CMS $1.1M
- [Cedars-Sinai Medical Center](https://troveproject.com/hospitals/cedars-sinai-medical-center/index.md) (Los Angeles): IRS $37.6M, CMS $29.9M
- [Santa Barbara Cottage Hospital](https://troveproject.com/hospitals/santa-barbara-cottage-hospital/index.md) (Santa Barbara): IRS $14.3M, CMS $7.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '946174066';
```

Page: https://troveproject.com/hospitals/stanford-health-care/ (updated 2026-12-10). All California hospitals: https://troveproject.com/hospitals/california/. Not medical, legal, or financial advice.
