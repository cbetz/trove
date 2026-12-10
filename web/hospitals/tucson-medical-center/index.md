# Tucson Medical Center charity care (Tucson, Arizona, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Tucson Medical Center in Tucson, AZ reported $1.0M ($1,041,944) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $10.4M ($10,368,033) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $9.3M larger than the IRS Schedule H figure (90% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $7,269,219 for uninsured patients (column 1) and $3,098,814 for insured patients (column 2).

The cost report also shows $30,874 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Tucson Medical Center
- Location: Tucson, Arizona
- EIN (IRS): 86-0137567
- CCN (CMS): 030006
- Ranked index position: #44 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,041,944
- IRS 990 Sch. H line 7a (c) gross: $1,041,944
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $40,498,075
- IRS 990 total community benefit: $47,367,528 (6.4% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $10,368,033
- CMS S-10 line 23 col 1 (uninsured): $7,269,219
- CMS S-10 line 23 col 2 (insured): $3,098,814
- CMS S-10 line 5 (DSH / provider tax): $30,874
- CMS S-10 line 30 (uncompensated care): $13,839,148
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$9,326,089 (90% of larger)
- Total expenses (IRS 990): $734,435,734
- Total operating expenses (CMS G-3): $768,235,456
- Home-county CDC SVI (2022): 89th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/860137567/202333199349327488/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=030006)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=860137567)

## Other ranked hospitals in Arizona

- [Western Regional Medical Center](https://troveproject.com/hospitals/western-regional-medical-center/index.md) (Goodyear): IRS $1.1M, CMS $18.1M
- [Flagstaff Medical Center](https://troveproject.com/hospitals/flagstaff-medical-center/index.md) (Flagstaff): IRS $22.0M, CMS $7.4M
- [Verde Valley Medical Center](https://troveproject.com/hospitals/verde-valley-medical-center/index.md) (Cottonwood): IRS $10.2M, CMS $3.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '860137567';
```

Page: https://troveproject.com/hospitals/tucson-medical-center/ (updated 2026-12-10). All Arizona hospitals: https://troveproject.com/hospitals/arizona/. Not medical, legal, or financial advice.
