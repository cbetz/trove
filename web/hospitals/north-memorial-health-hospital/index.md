# North Memorial Health Hospital charity care (Robbinsdale, Minnesota, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), North Memorial Health Hospital in Robbinsdale, MN reported $9.5M ($9,499,080) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.6M ($5,585,920) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $3.9M larger than the CMS Worksheet S-10 figure (41% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,600,019 for uninsured patients (column 1) and $985,901 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: North Memorial Health Hospital
- Location: Robbinsdale, Minnesota
- EIN (IRS): 41-0729979
- CCN (CMS): 240001
- Ranked index position: #133 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $9,499,080
- IRS 990 Sch. H line 7a (c) gross: $9,499,080
- IRS 990 Sch. H line 7b Medicaid (net): $45,858,476
- IRS 990 total community benefit: $65,162,132 (8.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,585,920
- CMS S-10 line 23 col 1 (uninsured): $4,600,019
- CMS S-10 line 23 col 2 (insured): $985,901
- CMS S-10 line 30 (uncompensated care): $7,971,597
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$3,913,160 (41% of larger)
- Total expenses (IRS 990): $782,577,139
- Total operating expenses (CMS G-3): $782,694,900
- Home-county CDC SVI (2022): 41st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/410729979/202333199349310773/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=240001)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=410729979)

## Other ranked hospitals in Minnesota

- [Regions Hospital](https://troveproject.com/hospitals/regions-hospital/index.md) (St Paul): IRS $21.3M, CMS $14.1M
- [Maple Grove Hospital](https://troveproject.com/hospitals/maple-grove-hospital/index.md) (Maple Grove): IRS $4.3M, CMS $1.9M
- [St. Cloud Hospital](https://troveproject.com/hospitals/st-cloud-hospital/index.md) (St Cloud): IRS $2.1M, CMS $4.2M
- [St. Marys Medical Center](https://troveproject.com/hospitals/st-marys-medical-center/index.md) (Duluth): IRS $1.6M, CMS $3.0M
- [Healtheast  St Johns Hospital](https://troveproject.com/hospitals/healtheast-st-johns-hospital/index.md) (Maplewood): IRS $4.7M, CMS $3.9M
- [Healtheast Woodwinds Hospital](https://troveproject.com/hospitals/healtheast-woodwinds-hospital/index.md) (Woodbury): IRS $3.1M, CMS $2.3M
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
WHERE ein = '410729979';
```

Page: https://troveproject.com/hospitals/north-memorial-health-hospital/ (updated 2026-12-10). All Minnesota hospitals: https://troveproject.com/hospitals/minnesota/. Not medical, legal, or financial advice.
