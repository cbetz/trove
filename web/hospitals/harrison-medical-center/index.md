# Harrison Medical Center charity care (Bremerton, Washington, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Harrison Medical Center in Bremerton, WA reported $2.6M ($2,577,518) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $6.2M ($6,225,678) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $3.6M larger than the IRS Schedule H figure (59% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,262,828 for uninsured patients (column 1) and $1,962,850 for insured patients (column 2).

The cost report also shows $3,760,669 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Harrison Medical Center
- Location: Bremerton, Washington
- EIN (IRS): 91-0565546
- CCN (CMS): 500039
- Ranked index position: #140 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,577,518
- IRS 990 Sch. H line 7a (c) gross: $2,577,518
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $37,493,626
- IRS 990 total community benefit: $54,648,497 (8.6% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $6,225,678
- CMS S-10 line 23 col 1 (uninsured): $4,262,828
- CMS S-10 line 23 col 2 (insured): $1,962,850
- CMS S-10 line 5 (DSH / provider tax): $3,760,669
- CMS S-10 line 30 (uncompensated care): $9,298,740
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$3,648,160 (59% of larger)
- Total expenses (IRS 990): $638,908,817
- Total operating expenses (CMS G-3): $638,908,819
- Home-county CDC SVI (2022): 33rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/910565546/202441299349303249/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=500039)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=910565546)

## Other ranked hospitals in Washington

- [Kadlec Regional Medical Center](https://troveproject.com/hospitals/kadlec-regional-medical-center/index.md) (Richland): IRS $15.0M, CMS $11.2M
- [Legacy Salmon Creek Hospital](https://troveproject.com/hospitals/legacy-salmon-creek-hospital/index.md) (Vancouver): IRS $7.1M, CMS $9.0M
- [Yakima Valley Memorial Hospital](https://troveproject.com/hospitals/yakima-valley-memorial-hospital/index.md) (Yakima): IRS $9.1M, CMS $10.7M
- [Swedish Edmonds](https://troveproject.com/hospitals/swedish-edmonds/index.md) (Edmonds): IRS $6.9M, CMS $7.9M
- [Overlake Hospital Medical Center](https://troveproject.com/hospitals/overlake-hospital-medical-center/index.md) (Bellevue): IRS $4.7M, CMS $3.8M
- [Wenatchee Valley Hospital](https://troveproject.com/hospitals/wenatchee-valley-hospital/index.md) (Wenatchee): IRS $2.8M, CMS $2.3M
- [Central Washington Hospital](https://troveproject.com/hospitals/central-washington-hospital/index.md) (Wenatchee): IRS $4.6M, CMS $4.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '910565546';
```

Page: https://troveproject.com/hospitals/harrison-medical-center/ (updated 2026-12-10). All Washington hospitals: https://troveproject.com/hospitals/washington/. Not medical, legal, or financial advice.
