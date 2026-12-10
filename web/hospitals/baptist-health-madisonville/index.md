# Baptist Health Madisonville charity care (Madisonville, Kentucky, TY2022)

For tax year 2022 (fiscal period ending 2023-08-31), Baptist Health Madisonville in Madisonville, KY reported $4.3M ($4,329,392) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.7M ($1,749,180) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $2.6M larger than the CMS Worksheet S-10 figure (60% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,442,236 for uninsured patients (column 1) and $306,944 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Baptist Health Madisonville
- Location: Madisonville, Kentucky
- EIN (IRS): 61-0654587
- CCN (CMS): 180093
- Ranked index position: #173 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,329,392
- IRS 990 Sch. H line 7a (c) gross: $4,329,392
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $6,447,148
- IRS 990 total community benefit: $22,971,466 (9.7% of 990 expenses)
- IRS 990 tax period: 2022-09-01 to 2023-08-31
- CMS S-10 line 23 col 3 (total): $1,749,180
- CMS S-10 line 23 col 1 (uninsured): $1,442,236
- CMS S-10 line 23 col 2 (insured): $306,944
- CMS S-10 line 30 (uncompensated care): $3,209,028
- CMS cost report period: 2022-09-01 to 2023-08-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$2,580,212 (60% of larger)
- Total expenses (IRS 990): $235,716,737
- Total operating expenses (CMS G-3): $232,593,175
- Home-county CDC SVI (2022): 63rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/610654587/202411979349302851/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=180093)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=610654587)

## Other ranked hospitals in Kentucky

- [University Of Louisville Hospital](https://troveproject.com/hospitals/university-of-louisville-hospital/index.md) (Louisville): IRS $7.1M, CMS $10.2M
- [Deaconess Henderson Hospital](https://troveproject.com/hospitals/deaconess-henderson-hospital/index.md) (Henderson): IRS $1.6M, CMS $3.5M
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
WHERE ein = '610654587';
```

Page: https://troveproject.com/hospitals/baptist-health-madisonville/ (updated 2026-12-10). All Kentucky hospitals: https://troveproject.com/hospitals/kentucky/. Not medical, legal, or financial advice.
