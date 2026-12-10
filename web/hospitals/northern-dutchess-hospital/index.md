# Northern Dutchess Hospital charity care (Rhinebeck, New York, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Northern Dutchess Hospital in Rhinebeck, NY reported $1.1M ($1,090,011) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.3M ($1,331,203) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $241K larger than the IRS Schedule H figure (18% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $484,221 for uninsured patients (column 1) and $846,982 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Northern Dutchess Hospital
- Location: Rhinebeck, New York
- EIN (IRS): 14-1338467
- CCN (CMS): 330049
- Ranked index position: #437 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,090,011
- IRS 990 Sch. H line 7a (c) gross: $1,090,011
- IRS 990 Sch. H line 7b Medicaid (net): $11,150,411
- IRS 990 total community benefit: $14,697,797 (8.2% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,331,203
- CMS S-10 line 23 col 1 (uninsured): $484,221
- CMS S-10 line 23 col 2 (insured): $846,982
- CMS S-10 line 30 (uncompensated care): $2,035,416
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$241,192 (18% of larger)
- Total expenses (IRS 990): $179,395,760
- Total operating expenses (CMS G-3): $179,277,749
- Home-county CDC SVI (2022): 45th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/141338467/202402219349301225/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=330049)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=141338467)

## Other ranked hospitals in New York

- [Long Island Jewish Medical Center](https://troveproject.com/hospitals/long-island-jewish-medical-center/index.md) (New Hyde Park): IRS $73.0M, CMS $36.9M
- [North Shore University Hospital](https://troveproject.com/hospitals/north-shore-university-hospital/index.md) (Manhasset): IRS $58.9M, CMS $26.9M
- [Maimonides Medical Center](https://troveproject.com/hospitals/maimonides-medical-center/index.md) (Brooklyn): IRS $45.9M, CMS $20.1M
- [Lenox Hill Hospital](https://troveproject.com/hospitals/lenox-hill-hospital/index.md) (New York): IRS $40.7M, CMS $22.0M
- [Montefiore Medical Center](https://troveproject.com/hospitals/montefiore-medical-center/index.md) (Bronx): IRS $38.9M, CMS $24.0M
- [Nyu Langone Hospitals](https://troveproject.com/hospitals/nyu-langone-hospitals/index.md) (New York): IRS $77.0M, CMS $89.3M
- [South Shore University Hospital](https://troveproject.com/hospitals/south-shore-university-hospital/index.md) (Bay Shore): IRS $23.6M, CMS $13.7M
- [Sbh Health System](https://troveproject.com/hospitals/sbh-health-system/index.md) (Bronx): IRS $3.5M, CMS $12.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '141338467';
```

Page: https://troveproject.com/hospitals/northern-dutchess-hospital/ (updated 2026-12-10). All New York hospitals: https://troveproject.com/hospitals/new-york/. Not medical, legal, or financial advice.
