# Deaconess Henderson Hospital charity care (Henderson, Kentucky, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Deaconess Henderson Hospital in Henderson, KY reported $1.6M ($1,580,603) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.5M ($3,456,092) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.9M larger than the IRS Schedule H figure (54% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,301,953 for uninsured patients (column 1) and $1,154,139 for insured patients (column 2).

The cost report also shows $14,091,163 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Deaconess Henderson Hospital
- Location: Henderson, Kentucky
- EIN (IRS): 61-0461753
- CCN (CMS): 180056
- Ranked index position: #221 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,580,603
- IRS 990 Sch. H line 7a (c) gross: $1,580,603
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $1,954,213 (1.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $3,456,092
- CMS S-10 line 23 col 1 (uninsured): $2,301,953
- CMS S-10 line 23 col 2 (insured): $1,154,139
- CMS S-10 line 5 (DSH / provider tax): $14,091,163
- CMS S-10 line 30 (uncompensated care): $4,997,773
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,875,489 (54% of larger)
- Total expenses (IRS 990): $122,208,405
- Total operating expenses (CMS G-3): $122,208,916
- Home-county CDC SVI (2022): 64th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/610461753/202422289349301892/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=180056)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=610461753)

## Other ranked hospitals in Kentucky

- [University Of Louisville Hospital](https://troveproject.com/hospitals/university-of-louisville-hospital/index.md) (Louisville): IRS $7.1M, CMS $10.2M
- [Baptist Health Madisonville](https://troveproject.com/hospitals/baptist-health-madisonville/index.md) (Madisonville): IRS $4.3M, CMS $1.7M
- [Ephraim Mcdowell Reg Med Ctr](https://troveproject.com/hospitals/ephraim-mcdowell-reg-med-ctr/index.md) (Danville): IRS $2.5M, CMS $2.1M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '610461753';
```

Page: https://troveproject.com/hospitals/deaconess-henderson-hospital/ (updated 2026-12-10). All Kentucky hospitals: https://troveproject.com/hospitals/kentucky/. Not medical, legal, or financial advice.
