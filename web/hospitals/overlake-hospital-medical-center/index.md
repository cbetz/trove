# Overlake Hospital Medical Center charity care (Bellevue, Washington, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Overlake Hospital Medical Center in Bellevue, WA reported $4.7M ($4,721,798) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $3.8M ($3,818,056) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $904K larger than the CMS Worksheet S-10 figure (19% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,770,850 for uninsured patients (column 1) and $2,047,206 for insured patients (column 2).

The cost report also shows $13,688,137 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Overlake Hospital Medical Center
- Location: Bellevue, Washington
- EIN (IRS): 91-0652651
- CCN (CMS): 500051
- Ranked index position: #320 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,721,798
- IRS 990 Sch. H line 7a (c) gross: $4,721,798
- IRS 990 Sch. H line 7b Medicaid (net): $34,131,461
- IRS 990 total community benefit: $43,372,379 (5.7% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $3,818,056
- CMS S-10 line 23 col 1 (uninsured): $1,770,850
- CMS S-10 line 23 col 2 (insured): $2,047,206
- CMS S-10 line 5 (DSH / provider tax): $13,688,137
- CMS S-10 line 30 (uncompensated care): $8,116,786
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$903,742 (19% of larger)
- Total expenses (IRS 990): $767,321,087
- Total operating expenses (CMS G-3): $772,738,794
- Home-county CDC SVI (2022): 38th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/910652651/202401319349303615/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=500051)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=910652651)

## Other ranked hospitals in Washington

- [Kadlec Regional Medical Center](https://troveproject.com/hospitals/kadlec-regional-medical-center/index.md) (Richland): IRS $15.0M, CMS $11.2M
- [Harrison Medical Center](https://troveproject.com/hospitals/harrison-medical-center/index.md) (Bremerton): IRS $2.6M, CMS $6.2M
- [Legacy Salmon Creek Hospital](https://troveproject.com/hospitals/legacy-salmon-creek-hospital/index.md) (Vancouver): IRS $7.1M, CMS $9.0M
- [Yakima Valley Memorial Hospital](https://troveproject.com/hospitals/yakima-valley-memorial-hospital/index.md) (Yakima): IRS $9.1M, CMS $10.7M
- [Swedish Edmonds](https://troveproject.com/hospitals/swedish-edmonds/index.md) (Edmonds): IRS $6.9M, CMS $7.9M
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
WHERE ein = '910652651';
```

Page: https://troveproject.com/hospitals/overlake-hospital-medical-center/ (updated 2026-12-10). All Washington hospitals: https://troveproject.com/hospitals/washington/. Not medical, legal, or financial advice.
