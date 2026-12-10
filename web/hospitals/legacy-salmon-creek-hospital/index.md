# Legacy Salmon Creek Hospital charity care (Vancouver, Washington, TY2022)

For tax year 2022 (fiscal period ending 2023-03-31), Legacy Salmon Creek Hospital in Vancouver, WA reported $7.1M ($7,091,001) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $9.0M ($9,015,809) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.9M larger than the IRS Schedule H figure (21% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,497,465 for uninsured patients (column 1) and $4,518,344 for insured patients (column 2).

The cost report also shows $3,077 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Legacy Salmon Creek Hospital
- Location: Vancouver, Washington
- EIN (IRS): 33-1065485
- CCN (CMS): 500150
- Ranked index position: #215 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,091,001
- IRS 990 Sch. H line 7a (c) gross: $7,091,001
- IRS 990 Sch. H line 7b Medicaid (net): $55,589,040
- IRS 990 total community benefit: $70,610,566 (13.5% of 990 expenses)
- IRS 990 tax period: 2022-04-01 to 2023-03-31
- CMS S-10 line 23 col 3 (total): $9,015,809
- CMS S-10 line 23 col 1 (uninsured): $4,497,465
- CMS S-10 line 23 col 2 (insured): $4,518,344
- CMS S-10 line 5 (DSH / provider tax): $3,077
- CMS S-10 line 30 (uncompensated care): $12,403,860
- CMS cost report period: 2022-04-01 to 2023-03-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,924,808 (21% of larger)
- Total expenses (IRS 990): $521,423,147
- Total operating expenses (CMS G-3): $504,520,491
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/331065485/202420469349303062/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=500150)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=331065485)

## Other ranked hospitals in Washington

- [Kadlec Regional Medical Center](https://troveproject.com/hospitals/kadlec-regional-medical-center/index.md) (Richland): IRS $15.0M, CMS $11.2M
- [Harrison Medical Center](https://troveproject.com/hospitals/harrison-medical-center/index.md) (Bremerton): IRS $2.6M, CMS $6.2M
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
WHERE ein = '331065485';
```

Page: https://troveproject.com/hospitals/legacy-salmon-creek-hospital/ (updated 2026-12-10). All Washington hospitals: https://troveproject.com/hospitals/washington/. Not medical, legal, or financial advice.
