# Gerald Champion Regional Medical Ctr charity care (Alamogordo, New Mexico, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Gerald Champion Regional Medical Ctr in Alamogordo, NM reported $4.9M ($4,852,377) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.2M ($2,183,912) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $2.7M larger than the CMS Worksheet S-10 figure (55% of the larger figure).

On IRS Schedule H line 7a, Gerald Champion Regional Medical Ctr reported $4,887,756 in gross expense (column c) minus $35,379 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,306,558 for uninsured patients (column 1) and $877,354 for insured patients (column 2).

The cost report also shows $4,259,278 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Gerald Champion Regional Medical Ctr
- Location: Alamogordo, New Mexico
- EIN (IRS): 85-0138775
- CCN (CMS): 320004
- Ranked index position: #166 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,852,377
- IRS 990 Sch. H line 7a (c) gross: $4,887,756
- IRS 990 Sch. H line 7a (d) offset: $35,379
- IRS 990 Sch. H line 7b Medicaid (net): $30,960,599
- IRS 990 total community benefit: $119,542,814 (42.8% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $2,183,912
- CMS S-10 line 23 col 1 (uninsured): $1,306,558
- CMS S-10 line 23 col 2 (insured): $877,354
- CMS S-10 line 5 (DSH / provider tax): $4,259,278
- CMS S-10 line 30 (uncompensated care): $3,760,597
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$2,668,465 (55% of larger)
- Total expenses (IRS 990): $279,588,075
- Total operating expenses (CMS G-3): $274,551,000
- Home-county CDC SVI (2022): 93rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/850138775/202411369349308031/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=320004)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=850138775)

## Other ranked hospitals in New Mexico

- [St. Vincent Hospital](https://troveproject.com/hospitals/st-vincent-hospital/index.md) (Santa Fe): IRS $10.2M, CMS $10.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '850138775';
```

Page: https://troveproject.com/hospitals/gerald-champion-regional-medical-ctr/ (updated 2026-12-10). All New Mexico hospitals: https://troveproject.com/hospitals/new-mexico/. Not medical, legal, or financial advice.
