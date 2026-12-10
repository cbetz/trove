# Ssm Saint Louis University Hospital charity care (St Louis, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Ssm Saint Louis University Hospital in St Louis, MO reported $11.3M ($11,300,895) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $20.5M ($20,520,709) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $9.2M larger than the IRS Schedule H figure (45% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $18,948,113 for uninsured patients (column 1) and $1,572,596 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Ssm Saint Louis University Hospital
- Location: St Louis, Missouri
- EIN (IRS): 47-4196634
- CCN (CMS): 260105
- Ranked index position: #46 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $11,300,895
- IRS 990 Sch. H line 7a (c) gross: $11,300,895
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $51,957,632 (6.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $20,520,709
- CMS S-10 line 23 col 1 (uninsured): $18,948,113
- CMS S-10 line 23 col 2 (insured): $1,572,596
- CMS S-10 line 30 (uncompensated care): $28,336,052
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$9,219,814 (45% of larger)
- Total expenses (IRS 990): $828,735,844
- Total operating expenses (CMS G-3): $821,492,905
- Home-county CDC SVI (2022): 81st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/474196634/202343199349330034/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=260105)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=474196634)

## Other ranked hospitals in Missouri

- [Heartland Regional Medical Center](https://troveproject.com/hospitals/heartland-regional-medical-center/index.md) (St Joseph): IRS $17.8M, CMS $26.1M
- [Coxhealth](https://troveproject.com/hospitals/coxhealth/index.md) (Springfield): IRS $25.5M, CMS $20.9M
- [Ssm Health-St. Marys-Jefferson City](https://troveproject.com/hospitals/ssm-health-st-marys-jefferson-city/index.md) (Jefferson City): IRS $1.3M, CMS $3.0M
- [St. Lukes Hospital](https://troveproject.com/hospitals/st-lukes-hospital/index.md) (Chesterfield): IRS $3.0M, CMS $4.2M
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
WHERE ein = '474196634';
```

Page: https://troveproject.com/hospitals/ssm-saint-louis-university-hospital/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
