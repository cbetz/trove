# South Peninsula Hospital charity care (Homer, Alaska, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), South Peninsula Hospital in Homer, AK reported $1.1M ($1,122,945) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.1M ($1,128,236) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $5K larger than the IRS Schedule H figure (0% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,128,236 for uninsured patients (column 1) and not reported for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: South Peninsula Hospital
- Location: Homer, Alaska
- EIN (IRS): 92-0037099
- CCN (CMS): 021313
- Ranked index position: #482 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,122,945
- IRS 990 Sch. H line 7a (c) gross: $1,122,945
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $3,661,068
- IRS 990 total community benefit: $21,885,660 (19.8% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,128,236
- CMS S-10 line 23 col 1 (uninsured): $1,128,236
- CMS S-10 line 30 (uncompensated care): $2,831,283
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$5,291 (0% of larger)
- Total expenses (IRS 990): $110,793,354
- Total operating expenses (CMS G-3): $115,988,853
- Home-county CDC SVI (2022): 47th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/920037099/202411189349300506/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=021313)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=920037099)

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '920037099';
```

Page: https://troveproject.com/hospitals/south-peninsula-hospital/ (updated 2026-12-10). All Alaska hospitals: https://troveproject.com/hospitals/alaska/. Not medical, legal, or financial advice.
