# University Of Vermont Medical Center charity care (Burlington, Vermont, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), University Of Vermont Medical Center in Burlington, VT reported $12.0M ($12,039,460) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $9.0M ($9,016,456) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $3.0M larger than the CMS Worksheet S-10 figure (25% of the larger figure).

On IRS Schedule H line 7a, University Of Vermont Medical Center reported $12,636,384 in gross expense (column c) minus $596,924 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $6,066,193 for uninsured patients (column 1) and $2,950,263 for insured patients (column 2).

The cost report also shows $25,622,044 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: University Of Vermont Medical Center
- Location: Burlington, Vermont
- EIN (IRS): 03-0219309
- CCN (CMS): 470003
- Ranked index position: #159 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $12,039,460
- IRS 990 Sch. H line 7a (c) gross: $12,636,384
- IRS 990 Sch. H line 7a (d) offset: $596,924
- IRS 990 Sch. H line 7b Medicaid (net): $213,720,229
- IRS 990 total community benefit: $293,436,034 (14.3% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $9,016,456
- CMS S-10 line 23 col 1 (uninsured): $6,066,193
- CMS S-10 line 23 col 2 (insured): $2,950,263
- CMS S-10 line 5 (DSH / provider tax): $25,622,044
- CMS S-10 line 30 (uncompensated care): $15,631,653
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$3,023,004 (25% of larger)
- Total expenses (IRS 990): $2,045,273,591
- Total operating expenses (CMS G-3): $2,058,745,014
- Home-county CDC SVI (2022): 22nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/30219309/202422279349301912/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=470003)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=30219309)

## Other ranked hospitals in Vermont

- [Central Vermont Hospital](https://troveproject.com/hospitals/central-vermont-hospital/index.md) (Barre): IRS $1.5M, CMS $1.9M
- [Rutland Regional Medical Center](https://troveproject.com/hospitals/rutland-regional-medical-center/index.md) (Rutland): IRS $2.8M, CMS $2.6M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '030219309';
```

Page: https://troveproject.com/hospitals/university-of-vermont-medical-center/ (updated 2026-12-10). All Vermont hospitals: https://troveproject.com/hospitals/vermont/. Not medical, legal, or financial advice.
