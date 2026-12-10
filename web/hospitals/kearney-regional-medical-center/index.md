# Kearney Regional Medical Center charity care (Kearney, Nebraska, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Kearney Regional Medical Center in Kearney, NE reported $7.1M ($7,084,419) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.1M ($7,085,001) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $582 larger than the IRS Schedule H figure (0% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $267,008 for uninsured patients (column 1) and $6,817,993 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Kearney Regional Medical Center
- Location: Kearney, Nebraska
- EIN (IRS): 87-3486516
- CCN (CMS): 280134
- Ranked index position: #487 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,084,419
- IRS 990 Sch. H line 7a (c) gross: $7,084,419
- IRS 990 Sch. H line 7b Medicaid (net): $2,892,950
- IRS 990 total community benefit: $9,977,369 (6.2% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $7,085,001
- CMS S-10 line 23 col 1 (uninsured): $267,008
- CMS S-10 line 23 col 2 (insured): $6,817,993
- CMS S-10 line 30 (uncompensated care): $7,557,247
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$582 (0% of larger)
- Total expenses (IRS 990): $160,048,094
- Total operating expenses (CMS G-3): $160,075,964
- Home-county CDC SVI (2022): 38th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/873486516/202333199349312178/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=280134)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=873486516)

## Other ranked hospitals in Nebraska

- [Bryan Medical Center](https://troveproject.com/hospitals/bryan-medical-center/index.md) (Lincoln): IRS $13.3M, CMS $20.2M
- [Chi Health Immanuel](https://troveproject.com/hospitals/chi-health-immanuel/index.md) (Omaha): IRS $3.4M, CMS $5.4M
- [Chi Health St. Elizabeth](https://troveproject.com/hospitals/chi-health-st-elizabeth/index.md) (Lincoln): IRS $3.8M, CMS $5.5M
- [Great Plains Health](https://troveproject.com/hospitals/great-plains-health/index.md) (North Platte): IRS $2.4M, CMS $3.9M
- [Chi Health Good Samaritan](https://troveproject.com/hospitals/chi-health-good-samaritan/index.md) (Kearney): IRS $2.8M, CMS $4.0M
- [Chi Health St. Francis](https://troveproject.com/hospitals/chi-health-st-francis/index.md) (Grand Island): IRS $2.2M, CMS $3.4M
- [Community Hospital Assocociation](https://troveproject.com/hospitals/community-hospital-assocociation/index.md) (Mccook): IRS $1.3M, CMS $1.5M
- [Nebraska Methodist Hospital](https://troveproject.com/hospitals/nebraska-methodist-hospital/index.md) (Omaha): IRS $9.5M, CMS $9.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '873486516';
```

Page: https://troveproject.com/hospitals/kearney-regional-medical-center/ (updated 2026-12-10). All Nebraska hospitals: https://troveproject.com/hospitals/nebraska/. Not medical, legal, or financial advice.
