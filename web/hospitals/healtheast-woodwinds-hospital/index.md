# Healtheast Woodwinds Hospital charity care (Woodbury, Minnesota, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Healtheast Woodwinds Hospital in Woodbury, MN reported $3.1M ($3,072,432) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.3M ($2,315,861) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $757K larger than the CMS Worksheet S-10 figure (25% of the larger figure).

On IRS Schedule H line 7a, Healtheast Woodwinds Hospital reported $3,300,791 in gross expense (column c) minus $228,359 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,929,706 for uninsured patients (column 1) and $386,155 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Healtheast Woodwinds Hospital
- Location: Woodbury, Minnesota
- EIN (IRS): 41-1592761
- CCN (CMS): 240213
- Ranked index position: #343 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,072,432
- IRS 990 Sch. H line 7a (c) gross: $3,300,791
- IRS 990 Sch. H line 7a (d) offset: $228,359
- IRS 990 Sch. H line 7b Medicaid (net): $12,051,980
- IRS 990 total community benefit: $22,436,181 (9.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,315,861
- CMS S-10 line 23 col 1 (uninsured): $1,929,706
- CMS S-10 line 23 col 2 (insured): $386,155
- CMS S-10 line 30 (uncompensated care): $3,565,265
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$756,571 (25% of larger)
- Total expenses (IRS 990): $229,918,297
- Total operating expenses (CMS G-3): $221,827,969
- Home-county CDC SVI (2022): 5th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/411592761/202323119349303617/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=240213)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=411592761)

## Other ranked hospitals in Minnesota

- [Regions Hospital](https://troveproject.com/hospitals/regions-hospital/index.md) (St Paul): IRS $21.3M, CMS $14.1M
- [North Memorial Health Hospital](https://troveproject.com/hospitals/north-memorial-health-hospital/index.md) (Robbinsdale): IRS $9.5M, CMS $5.6M
- [Maple Grove Hospital](https://troveproject.com/hospitals/maple-grove-hospital/index.md) (Maple Grove): IRS $4.3M, CMS $1.9M
- [St. Cloud Hospital](https://troveproject.com/hospitals/st-cloud-hospital/index.md) (St Cloud): IRS $2.1M, CMS $4.2M
- [St. Marys Medical Center](https://troveproject.com/hospitals/st-marys-medical-center/index.md) (Duluth): IRS $1.6M, CMS $3.0M
- [Healtheast  St Johns Hospital](https://troveproject.com/hospitals/healtheast-st-johns-hospital/index.md) (Maplewood): IRS $4.7M, CMS $3.9M
- [St. Lukes Hospital Of Duluth](https://troveproject.com/hospitals/st-lukes-hospital-of-duluth/index.md) (Duluth): IRS $2.1M, CMS $2.7M
- [Glencoe Regional Health Services](https://troveproject.com/hospitals/glencoe-regional-health-services/index.md) (Glencoe): IRS $1.5M, CMS $2.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '411592761';
```

Page: https://troveproject.com/hospitals/healtheast-woodwinds-hospital/ (updated 2026-12-10). All Minnesota hospitals: https://troveproject.com/hospitals/minnesota/. Not medical, legal, or financial advice.
