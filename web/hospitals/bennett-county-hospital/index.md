# Bennett County Hospital charity care (Martin, South Dakota, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Bennett County Hospital in Martin, SD reported $1.1M ($1,132,619) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.4M ($1,445,842) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $313K larger than the IRS Schedule H figure (22% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $37,936 for uninsured patients (column 1) and $1,407,906 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Bennett County Hospital
- Location: Martin, South Dakota
- EIN (IRS): 43-2040599
- CCN (CMS): 431314
- Ranked index position: #419 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,132,619
- IRS 990 Sch. H line 7a (c) gross: $1,132,619
- IRS 990 Sch. H line 7b Medicaid (net): $763,085
- IRS 990 total community benefit: $2,054,841 (15.7% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,445,842
- CMS S-10 line 23 col 1 (uninsured): $37,936
- CMS S-10 line 23 col 2 (insured): $1,407,906
- CMS S-10 line 30 (uncompensated care): $1,604,979
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$313,223 (22% of larger)
- Total expenses (IRS 990): $13,124,177
- Total operating expenses (CMS G-3): $13,076,051
- Home-county CDC SVI (2022): 81st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/432040599/202303199349305360/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=431314)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=432040599)

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '432040599';
```

Page: https://troveproject.com/hospitals/bennett-county-hospital/ (updated 2026-12-10). All South Dakota hospitals: https://troveproject.com/hospitals/south-dakota/. Not medical, legal, or financial advice.
