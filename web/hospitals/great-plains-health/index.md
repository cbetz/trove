# Great Plains Health charity care (North Platte, Nebraska, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Great Plains Health in North Platte, NE reported $2.4M ($2,403,668) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.9M ($3,885,450) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.5M larger than the IRS Schedule H figure (38% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,343,440 for uninsured patients (column 1) and $2,542,010 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Great Plains Health
- Location: North Platte, Nebraska
- EIN (IRS): 47-0662290
- CCN (CMS): 280065
- Ranked index position: #258 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,403,668
- IRS 990 Sch. H line 7a (c) gross: $2,403,668
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $13,854,893
- IRS 990 total community benefit: $19,332,113 (7.5% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $3,885,450
- CMS S-10 line 23 col 1 (uninsured): $1,343,440
- CMS S-10 line 23 col 2 (insured): $2,542,010
- CMS S-10 line 30 (uncompensated care): $5,205,478
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,481,782 (38% of larger)
- Total expenses (IRS 990): $258,362,674
- Total operating expenses (CMS G-3): $258,368,039
- Home-county CDC SVI (2022): 46th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/470662290/202303149349301710/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=280065)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=470662290)

## Other ranked hospitals in Nebraska

- [Bryan Medical Center](https://troveproject.com/hospitals/bryan-medical-center/index.md) (Lincoln): IRS $13.3M, CMS $20.2M
- [Chi Health Immanuel](https://troveproject.com/hospitals/chi-health-immanuel/index.md) (Omaha): IRS $3.4M, CMS $5.4M
- [Chi Health St. Elizabeth](https://troveproject.com/hospitals/chi-health-st-elizabeth/index.md) (Lincoln): IRS $3.8M, CMS $5.5M
- [Chi Health Good Samaritan](https://troveproject.com/hospitals/chi-health-good-samaritan/index.md) (Kearney): IRS $2.8M, CMS $4.0M
- [Chi Health St. Francis](https://troveproject.com/hospitals/chi-health-st-francis/index.md) (Grand Island): IRS $2.2M, CMS $3.4M
- [Community Hospital Assocociation](https://troveproject.com/hospitals/community-hospital-assocociation/index.md) (Mccook): IRS $1.3M, CMS $1.5M
- [Nebraska Methodist Hospital](https://troveproject.com/hospitals/nebraska-methodist-hospital/index.md) (Omaha): IRS $9.5M, CMS $9.2M
- [Fremont Health](https://troveproject.com/hospitals/fremont-health/index.md) (Fremont): IRS $3.6M, CMS $3.6M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '470662290';
```

Page: https://troveproject.com/hospitals/great-plains-health/ (updated 2026-12-10). All Nebraska hospitals: https://troveproject.com/hospitals/nebraska/. Not medical, legal, or financial advice.
