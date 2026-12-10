# The Unity Hospital Of Rochester charity care (Rochester, New York, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), The Unity Hospital Of Rochester in Rochester, NY reported $5.3M ($5,263,643) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.3M ($7,322,391) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.1M larger than the IRS Schedule H figure (28% of the larger figure).

On IRS Schedule H line 7a, The Unity Hospital Of Rochester reported $8,495,925 in gross expense (column c) minus $3,232,282 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,351,323 for uninsured patients (column 1) and $5,971,068 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: The Unity Hospital Of Rochester
- Location: Rochester, New York
- EIN (IRS): 23-7221763
- CCN (CMS): 330226
- Ranked index position: #202 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,263,643
- IRS 990 Sch. H line 7a (c) gross: $8,495,925
- IRS 990 Sch. H line 7a (d) offset: $3,232,282
- IRS 990 Sch. H line 7b Medicaid (net): $27,073,698
- IRS 990 total community benefit: $114,309,951 (17.2% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $7,322,391
- CMS S-10 line 23 col 1 (uninsured): $1,351,323
- CMS S-10 line 23 col 2 (insured): $5,971,068
- CMS S-10 line 30 (uncompensated care): $9,072,477
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): +$2,058,748 (28% of larger)
- Total expenses (IRS 990): $664,863,232
- Total operating expenses (CMS G-3): $673,114,817
- Home-county CDC SVI (2022): 59th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/237221763/202303179349306750/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=330226)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=237221763)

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
WHERE ein = '237221763';
```

Page: https://troveproject.com/hospitals/the-unity-hospital-of-rochester/ (updated 2026-12-10). All New York hospitals: https://troveproject.com/hospitals/new-york/. Not medical, legal, or financial advice.
