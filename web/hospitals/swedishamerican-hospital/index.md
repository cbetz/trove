# Swedishamerican Hospital charity care (Rockford, Illinois, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Swedishamerican Hospital in Rockford, IL reported $8.8M ($8,823,632) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $13.9M ($13,944,055) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $5.1M larger than the IRS Schedule H figure (37% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $9,293,675 for uninsured patients (column 1) and $4,650,380 for insured patients (column 2).

The cost report also shows $67,479,370 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Swedishamerican Hospital
- Location: Rockford, Illinois
- EIN (IRS): 36-2222696
- CCN (CMS): 140228
- Ranked index position: #98 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $8,823,632
- IRS 990 Sch. H line 7a (c) gross: $8,823,632
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $9,441,594
- IRS 990 total community benefit: $64,195,927 (8.2% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $13,944,055
- CMS S-10 line 23 col 1 (uninsured): $9,293,675
- CMS S-10 line 23 col 2 (insured): $4,650,380
- CMS S-10 line 5 (DSH / provider tax): $67,479,370
- CMS S-10 line 30 (uncompensated care): $15,603,100
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$5,120,423 (37% of larger)
- Total expenses (IRS 990): $786,870,384
- Total operating expenses (CMS G-3): $773,019,548
- Home-county CDC SVI (2022): 77th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/362222696/202421289349301762/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=140228)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=362222696)

## Other ranked hospitals in Illinois

- [University Of Chicago Hospitals](https://troveproject.com/hospitals/university-of-chicago-hospitals/index.md) (Chicago): IRS $23.0M, CMS $30.7M
- [Carle Foundation Hospital](https://troveproject.com/hospitals/carle-foundation-hospital/index.md) (Urbana): IRS $13.5M, CMS $20.4M
- [Alexian Brothers Medical Center](https://troveproject.com/hospitals/alexian-brothers-medical-center/index.md) (Elk Grove Village): IRS $6.6M, CMS $11.5M
- [St. Alexius Medical Center](https://troveproject.com/hospitals/st-alexius-medical-center/index.md) (Hoffman Estates): IRS $7.8M, CMS $12.7M
- [Adventist Bolingbrook Hospital](https://troveproject.com/hospitals/adventist-bolingbrook-hospital/index.md) (Bolingbrook): IRS $4.8M, CMS $9.4M
- [Silver Cross Hospital](https://troveproject.com/hospitals/silver-cross-hospital/index.md) (New Lenox): IRS $2.5M, CMS $5.2M
- [Anderson Hospital](https://troveproject.com/hospitals/anderson-hospital/index.md) (Maryville): IRS $1.0M, CMS $3.3M
- [Riverside Medical Center](https://troveproject.com/hospitals/riverside-medical-center/index.md) (Kankakee): IRS $1.2M, CMS $3.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '362222696';
```

Page: https://troveproject.com/hospitals/swedishamerican-hospital/ (updated 2026-12-10). All Illinois hospitals: https://troveproject.com/hospitals/illinois/. Not medical, legal, or financial advice.
