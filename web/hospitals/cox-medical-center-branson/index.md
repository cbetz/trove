# Cox Medical Center Branson charity care (Branson, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Cox Medical Center Branson in Branson, MO reported $6.0M ($6,036,349) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.0M ($5,004,318) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.0M larger than the CMS Worksheet S-10 figure (17% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,953,605 for uninsured patients (column 1) and $50,713 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Cox Medical Center Branson
- Location: Branson, Missouri
- EIN (IRS): 44-0584290
- CCN (CMS): 260094
- Ranked index position: #304 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,036,349
- IRS 990 Sch. H line 7a (c) gross: $6,036,349
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $11,586,721 (4.9% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $5,004,318
- CMS S-10 line 23 col 1 (uninsured): $4,953,605
- CMS S-10 line 23 col 2 (insured): $50,713
- CMS S-10 line 30 (uncompensated care): $7,903,430
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,032,031 (17% of larger)
- Total expenses (IRS 990): $237,735,325
- Total operating expenses (CMS G-3): $237,781,045
- Home-county CDC SVI (2022): 79th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/440584290/202432279349303018/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=260094)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=440584290)

## Other ranked hospitals in Missouri

- [Ssm Saint Louis University Hospital](https://troveproject.com/hospitals/ssm-saint-louis-university-hospital/index.md) (St Louis): IRS $11.3M, CMS $20.5M
- [Heartland Regional Medical Center](https://troveproject.com/hospitals/heartland-regional-medical-center/index.md) (St Joseph): IRS $17.8M, CMS $26.1M
- [Coxhealth](https://troveproject.com/hospitals/coxhealth/index.md) (Springfield): IRS $25.5M, CMS $20.9M
- [Ssm Health-St. Marys-Jefferson City](https://troveproject.com/hospitals/ssm-health-st-marys-jefferson-city/index.md) (Jefferson City): IRS $1.3M, CMS $3.0M
- [St. Lukes Hospital](https://troveproject.com/hospitals/st-lukes-hospital/index.md) (Chesterfield): IRS $3.0M, CMS $4.2M
- [Boone Hospital Center](https://troveproject.com/hospitals/boone-hospital-center/index.md) (Columbia): IRS $1.7M, CMS $2.9M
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
WHERE ein = '440584290';
```

Page: https://troveproject.com/hospitals/cox-medical-center-branson/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
