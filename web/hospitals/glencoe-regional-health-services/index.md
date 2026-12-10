# Glencoe Regional Health Services charity care (Glencoe, Minnesota, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Glencoe Regional Health Services in Glencoe, MN reported $1.5M ($1,472,187) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.0M ($2,034,349) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $562K larger than the IRS Schedule H figure (28% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $886,405 for uninsured patients (column 1) and $1,147,944 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Glencoe Regional Health Services
- Location: Glencoe, Minnesota
- EIN (IRS): 41-1949230
- CCN (CMS): 241355
- Ranked index position: #372 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,472,187
- IRS 990 Sch. H line 7a (c) gross: $1,472,187
- IRS 990 Sch. H line 7b Medicaid (net): $3,226,976
- IRS 990 total community benefit: $5,162,952 (7.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,034,349
- CMS S-10 line 23 col 1 (uninsured): $886,405
- CMS S-10 line 23 col 2 (insured): $1,147,944
- CMS S-10 line 30 (uncompensated care): $2,371,354
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$562,162 (28% of larger)
- Total expenses (IRS 990): $74,218,441
- Total operating expenses (CMS G-3): $74,233,239
- Home-county CDC SVI (2022): 11th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/411949230/202332089349300728/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=241355)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=411949230)

## Other ranked hospitals in Minnesota

- [Regions Hospital](https://troveproject.com/hospitals/regions-hospital/index.md) (St Paul): IRS $21.3M, CMS $14.1M
- [North Memorial Health Hospital](https://troveproject.com/hospitals/north-memorial-health-hospital/index.md) (Robbinsdale): IRS $9.5M, CMS $5.6M
- [Maple Grove Hospital](https://troveproject.com/hospitals/maple-grove-hospital/index.md) (Maple Grove): IRS $4.3M, CMS $1.9M
- [St. Cloud Hospital](https://troveproject.com/hospitals/st-cloud-hospital/index.md) (St Cloud): IRS $2.1M, CMS $4.2M
- [St. Marys Medical Center](https://troveproject.com/hospitals/st-marys-medical-center/index.md) (Duluth): IRS $1.6M, CMS $3.0M
- [Healtheast  St Johns Hospital](https://troveproject.com/hospitals/healtheast-st-johns-hospital/index.md) (Maplewood): IRS $4.7M, CMS $3.9M
- [Healtheast Woodwinds Hospital](https://troveproject.com/hospitals/healtheast-woodwinds-hospital/index.md) (Woodbury): IRS $3.1M, CMS $2.3M
- [St. Lukes Hospital Of Duluth](https://troveproject.com/hospitals/st-lukes-hospital-of-duluth/index.md) (Duluth): IRS $2.1M, CMS $2.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '411949230';
```

Page: https://troveproject.com/hospitals/glencoe-regional-health-services/ (updated 2026-12-10). All Minnesota hospitals: https://troveproject.com/hospitals/minnesota/. Not medical, legal, or financial advice.
