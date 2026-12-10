# Santa Barbara Cottage Hospital charity care (Santa Barbara, California, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Santa Barbara Cottage Hospital in Santa Barbara, CA reported $14.3M ($14,328,638) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.4M ($7,435,136) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $6.9M larger than the CMS Worksheet S-10 figure (48% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $5,254,751 for uninsured patients (column 1) and $2,180,385 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Santa Barbara Cottage Hospital
- Location: Santa Barbara, California
- EIN (IRS): 95-1644629
- CCN (CMS): 050396
- Ranked index position: #74 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $14,328,638
- IRS 990 Sch. H line 7a (c) gross: $14,328,638
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $104,371,063
- IRS 990 total community benefit: $167,203,169 (19.5% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $7,435,136
- CMS S-10 line 23 col 1 (uninsured): $5,254,751
- CMS S-10 line 23 col 2 (insured): $2,180,385
- CMS S-10 line 30 (uncompensated care): $8,667,448
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$6,893,502 (48% of larger)
- Total expenses (IRS 990): $858,457,659
- Total operating expenses (CMS G-3): $825,800,713
- Home-county CDC SVI (2022): 87th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/951644629/202303189349317150/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=050396)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=951644629)

## Other ranked hospitals in California

- [Northbay Hospital Group](https://troveproject.com/hospitals/northbay-hospital-group/index.md) (Fairfield): IRS $30.0M, CMS $6.7M
- [Martin Luther King Community Hosp](https://troveproject.com/hospitals/martin-luther-king-community-hosp/index.md) (Los Angeles): IRS $31.1M, CMS $15.6M
- [Sharp Memorial Hospital](https://troveproject.com/hospitals/sharp-memorial-hospital/index.md) (San Diego): IRS $6.6M, CMS $16.9M
- [Grossmont Hospital](https://troveproject.com/hospitals/grossmont-hospital/index.md) (La Mesa): IRS $6.0M, CMS $15.3M
- [Stanford Health Care Tri-Valley](https://troveproject.com/hospitals/stanford-health-care-tri-valley/index.md) (Pleasanton): IRS $2.0M, CMS $10.4M
- [Oroville Hospital](https://troveproject.com/hospitals/oroville-hospital/index.md) (Oroville): IRS $8.8M, CMS $1.1M
- [Cedars-Sinai Medical Center](https://troveproject.com/hospitals/cedars-sinai-medical-center/index.md) (Los Angeles): IRS $37.6M, CMS $29.9M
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
WHERE ein = '951644629';
```

Page: https://troveproject.com/hospitals/santa-barbara-cottage-hospital/ (updated 2026-12-10). All California hospitals: https://troveproject.com/hospitals/california/. Not medical, legal, or financial advice.
