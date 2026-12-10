# Central Vermont Hospital charity care (Barre, Vermont, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Central Vermont Hospital in Barre, VT reported $1.5M ($1,495,928) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.9M ($1,884,413) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $388K larger than the IRS Schedule H figure (21% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,226,030 for uninsured patients (column 1) and $658,383 for insured patients (column 2).

The cost report also shows $1,352,662 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Central Vermont Hospital
- Location: Barre, Vermont
- EIN (IRS): 22-2547186
- CCN (CMS): 470001
- Ranked index position: #399 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,495,928
- IRS 990 Sch. H line 7a (c) gross: $1,495,928
- IRS 990 Sch. H line 7b Medicaid (net): $36,477,238
- IRS 990 total community benefit: $41,786,036 (14.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,884,413
- CMS S-10 line 23 col 1 (uninsured): $1,226,030
- CMS S-10 line 23 col 2 (insured): $658,383
- CMS S-10 line 5 (DSH / provider tax): $1,352,662
- CMS S-10 line 30 (uncompensated care): $5,113,733
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$388,485 (21% of larger)
- Total expenses (IRS 990): $290,980,110
- Total operating expenses (CMS G-3): $290,884,614
- Home-county CDC SVI (2022): 16th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/222547186/202432279349301843/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=470001)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=222547186)

## Other ranked hospitals in Vermont

- [University Of Vermont Medical Center](https://troveproject.com/hospitals/university-of-vermont-medical-center/index.md) (Burlington): IRS $12.0M, CMS $9.0M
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
WHERE ein = '222547186';
```

Page: https://troveproject.com/hospitals/central-vermont-hospital/ (updated 2026-12-10). All Vermont hospitals: https://troveproject.com/hospitals/vermont/. Not medical, legal, or financial advice.
