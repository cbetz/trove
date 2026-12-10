# Regions Hospital charity care (St Paul, Minnesota, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Regions Hospital in St Paul, MN reported $21.3M ($21,303,597) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $14.1M ($14,071,807) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $7.2M larger than the CMS Worksheet S-10 figure (34% of the larger figure).

On IRS Schedule H line 7a, Regions Hospital reported $22,997,735 in gross expense (column c) minus $1,694,138 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $10,732,483 for uninsured patients (column 1) and $3,339,324 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Regions Hospital
- Location: St Paul, Minnesota
- EIN (IRS): 41-0956618
- CCN (CMS): 240106
- Ranked index position: #69 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $21,303,597
- IRS 990 Sch. H line 7a (c) gross: $22,997,735
- IRS 990 Sch. H line 7a (d) offset: $1,694,138
- IRS 990 total community benefit: $46,574,707 (5.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $14,071,807
- CMS S-10 line 23 col 1 (uninsured): $10,732,483
- CMS S-10 line 23 col 2 (insured): $3,339,324
- CMS S-10 line 30 (uncompensated care): $16,088,417
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): −$7,231,790 (34% of larger)
- Total expenses (IRS 990): $927,637,142
- Total operating expenses (CMS G-3): $927,928,887
- Home-county CDC SVI (2022): 71st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/410956618/202333189349301598/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=240106)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=410956618)

## Other ranked hospitals in Minnesota

- [North Memorial Health Hospital](https://troveproject.com/hospitals/north-memorial-health-hospital/index.md) (Robbinsdale): IRS $9.5M, CMS $5.6M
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
WHERE ein = '410956618';
```

Page: https://troveproject.com/hospitals/regions-hospital/ (updated 2026-12-10). All Minnesota hospitals: https://troveproject.com/hospitals/minnesota/. Not medical, legal, or financial advice.
