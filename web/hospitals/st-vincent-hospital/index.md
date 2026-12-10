# St. Vincent Hospital charity care (Santa Fe, New Mexico, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St. Vincent Hospital in Santa Fe, NM reported $10.2M ($10,169,466) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $10.4M ($10,403,345) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $234K larger than the IRS Schedule H figure (2% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $8,301,060 for uninsured patients (column 1) and $2,102,285 for insured patients (column 2).

The cost report also shows $10,067,318 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Vincent Hospital
- Location: Santa Fe, New Mexico
- EIN (IRS): 85-0106941
- CCN (CMS): 320002
- Ranked index position: #438 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $10,169,466
- IRS 990 Sch. H line 7a (c) gross: $10,169,466
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $26,520,265 (4.8% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $10,403,345
- CMS S-10 line 23 col 1 (uninsured): $8,301,060
- CMS S-10 line 23 col 2 (insured): $2,102,285
- CMS S-10 line 5 (DSH / provider tax): $10,067,318
- CMS S-10 line 30 (uncompensated care): $11,449,482
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$233,879 (2% of larger)
- Total expenses (IRS 990): $553,956,987
- Total operating expenses (CMS G-3): $557,851,967
- Home-county CDC SVI (2022): 76th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/850106941/202401289349303100/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=320002)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=850106941)

## Other ranked hospitals in New Mexico

- [Gerald Champion Regional Medical Ctr](https://troveproject.com/hospitals/gerald-champion-regional-medical-ctr/index.md) (Alamogordo): IRS $4.9M, CMS $2.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '850106941';
```

Page: https://troveproject.com/hospitals/st-vincent-hospital/ (updated 2026-12-10). All New Mexico hospitals: https://troveproject.com/hospitals/new-mexico/. Not medical, legal, or financial advice.
