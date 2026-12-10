# St. Lukes Hospital charity care (Chesterfield, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St. Lukes Hospital in Chesterfield, MO reported $3.0M ($2,990,698) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.2M ($4,225,913) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.2M larger than the IRS Schedule H figure (29% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,045,260 for uninsured patients (column 1) and $3,180,653 for insured patients (column 2).

The cost report also shows $537,525 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Lukes Hospital
- Location: Chesterfield, Missouri
- EIN (IRS): 43-0652680
- CCN (CMS): 260179
- Ranked index position: #283 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,990,698
- IRS 990 Sch. H line 7a (c) gross: $2,990,698
- IRS 990 Sch. H line 7b Medicaid (net): $5,696,532
- IRS 990 total community benefit: $14,045,462 (2.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $4,225,913
- CMS S-10 line 23 col 1 (uninsured): $1,045,260
- CMS S-10 line 23 col 2 (insured): $3,180,653
- CMS S-10 line 5 (DSH / provider tax): $537,525
- CMS S-10 line 30 (uncompensated care): $7,090,722
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,235,215 (29% of larger)
- Total expenses (IRS 990): $581,965,046
- Total operating expenses (CMS G-3): $557,870,585
- Home-county CDC SVI (2022): 34th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/430652680/202431349349301838/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=260179)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=430652680)

## Other ranked hospitals in Missouri

- [Ssm Saint Louis University Hospital](https://troveproject.com/hospitals/ssm-saint-louis-university-hospital/index.md) (St Louis): IRS $11.3M, CMS $20.5M
- [Heartland Regional Medical Center](https://troveproject.com/hospitals/heartland-regional-medical-center/index.md) (St Joseph): IRS $17.8M, CMS $26.1M
- [Coxhealth](https://troveproject.com/hospitals/coxhealth/index.md) (Springfield): IRS $25.5M, CMS $20.9M
- [Ssm Health-St. Marys-Jefferson City](https://troveproject.com/hospitals/ssm-health-st-marys-jefferson-city/index.md) (Jefferson City): IRS $1.3M, CMS $3.0M
- [Boone Hospital Center](https://troveproject.com/hospitals/boone-hospital-center/index.md) (Columbia): IRS $1.7M, CMS $2.9M
- [Cox Medical Center Branson](https://troveproject.com/hospitals/cox-medical-center-branson/index.md) (Branson): IRS $6.0M, CMS $5.0M
- [Capital Region Medical Center](https://troveproject.com/hospitals/capital-region-medical-center/index.md) (Jefferson City): IRS $4.5M, CMS $5.2M
- [Freeman Neosho Hospital](https://troveproject.com/hospitals/freeman-neosho-hospital/index.md) (Neosho): IRS $1.1M, CMS $1.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '430652680';
```

Page: https://troveproject.com/hospitals/st-lukes-hospital/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
