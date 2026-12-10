# Torrance Memorial Medical Center charity care (Torrance, California, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Torrance Memorial Medical Center in Torrance, CA reported $5.1M ($5,054,954) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.3M ($5,332,618) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $278K larger than the IRS Schedule H figure (5% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $3,316,003 for uninsured patients (column 1) and $2,016,615 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Torrance Memorial Medical Center
- Location: Torrance, California
- EIN (IRS): 95-1644042
- CCN (CMS): 050351
- Ranked index position: #427 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,054,954
- IRS 990 Sch. H line 7a (c) gross: $5,054,954
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $30,592,027
- IRS 990 total community benefit: $42,823,325 (5.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $5,332,618
- CMS S-10 line 23 col 1 (uninsured): $3,316,003
- CMS S-10 line 23 col 2 (insured): $2,016,615
- CMS S-10 line 30 (uncompensated care): $7,457,980
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$277,664 (5% of larger)
- Total expenses (IRS 990): $790,447,555
- Total operating expenses (CMS G-3): $789,946,478
- Home-county CDC SVI (2022): 86th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/951644042/202421359349313557/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=050351)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=951644042)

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
WHERE ein = '951644042';
```

Page: https://troveproject.com/hospitals/torrance-memorial-medical-center/ (updated 2026-12-10). All California hospitals: https://troveproject.com/hospitals/california/. Not medical, legal, or financial advice.
