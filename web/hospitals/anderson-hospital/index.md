# Anderson Hospital charity care (Maryville, Illinois, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Anderson Hospital in Maryville, IL reported $1.0M ($1,002,844) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.3M ($3,321,732) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.3M larger than the IRS Schedule H figure (70% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,659,117 for uninsured patients (column 1) and $1,662,615 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Anderson Hospital
- Location: Maryville, Illinois
- EIN (IRS): 37-0662561
- CCN (CMS): 140289
- Ranked index position: #187 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,002,844
- IRS 990 Sch. H line 7a (c) gross: $1,002,844
- IRS 990 Sch. H line 7b Medicaid (net): $3,976,363
- IRS 990 total community benefit: $7,721,500 (4.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,321,732
- CMS S-10 line 23 col 1 (uninsured): $1,659,117
- CMS S-10 line 23 col 2 (insured): $1,662,615
- CMS S-10 line 30 (uncompensated care): $4,857,366
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$2,318,888 (70% of larger)
- Total expenses (IRS 990): $178,704,005
- Total operating expenses (CMS G-3): $178,704,330
- Home-county CDC SVI (2022): 26th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/370662561/202313189349306756/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=140289)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=370662561)

## Other ranked hospitals in Illinois

- [University Of Chicago Hospitals](https://troveproject.com/hospitals/university-of-chicago-hospitals/index.md) (Chicago): IRS $23.0M, CMS $30.7M
- [Carle Foundation Hospital](https://troveproject.com/hospitals/carle-foundation-hospital/index.md) (Urbana): IRS $13.5M, CMS $20.4M
- [Swedishamerican Hospital](https://troveproject.com/hospitals/swedishamerican-hospital/index.md) (Rockford): IRS $8.8M, CMS $13.9M
- [Alexian Brothers Medical Center](https://troveproject.com/hospitals/alexian-brothers-medical-center/index.md) (Elk Grove Village): IRS $6.6M, CMS $11.5M
- [St. Alexius Medical Center](https://troveproject.com/hospitals/st-alexius-medical-center/index.md) (Hoffman Estates): IRS $7.8M, CMS $12.7M
- [Adventist Bolingbrook Hospital](https://troveproject.com/hospitals/adventist-bolingbrook-hospital/index.md) (Bolingbrook): IRS $4.8M, CMS $9.4M
- [Silver Cross Hospital](https://troveproject.com/hospitals/silver-cross-hospital/index.md) (New Lenox): IRS $2.5M, CMS $5.2M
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
WHERE ein = '370662561';
```

Page: https://troveproject.com/hospitals/anderson-hospital/ (updated 2026-12-10). All Illinois hospitals: https://troveproject.com/hospitals/illinois/. Not medical, legal, or financial advice.
