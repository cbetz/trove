# Yakima Valley Memorial Hospital charity care (Yakima, Washington, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Yakima Valley Memorial Hospital in Yakima, WA reported $9.1M ($9,147,163) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $10.7M ($10,735,244) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.6M larger than the IRS Schedule H figure (15% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $8,472,243 for uninsured patients (column 1) and $2,263,001 for insured patients (column 2).

The cost report also shows $3,888,480 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Yakima Valley Memorial Hospital
- Location: Yakima, Washington
- EIN (IRS): 91-0567263
- CCN (CMS): 500036
- Ranked index position: #252 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $9,147,163
- IRS 990 Sch. H line 7a (c) gross: $9,147,163
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $51,424,540
- IRS 990 total community benefit: $73,397,577 (13.2% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $10,735,244
- CMS S-10 line 23 col 1 (uninsured): $8,472,243
- CMS S-10 line 23 col 2 (insured): $2,263,001
- CMS S-10 line 5 (DSH / provider tax): $3,888,480
- CMS S-10 line 30 (uncompensated care): $12,082,733
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$1,588,081 (15% of larger)
- Total expenses (IRS 990): $555,805,297
- Total operating expenses (CMS G-3): $576,589,652
- Home-county CDC SVI (2022): 96th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/910567263/202343199349327474/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=500036)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=910567263)

## Other ranked hospitals in Washington

- [Kadlec Regional Medical Center](https://troveproject.com/hospitals/kadlec-regional-medical-center/index.md) (Richland): IRS $15.0M, CMS $11.2M
- [Harrison Medical Center](https://troveproject.com/hospitals/harrison-medical-center/index.md) (Bremerton): IRS $2.6M, CMS $6.2M
- [Legacy Salmon Creek Hospital](https://troveproject.com/hospitals/legacy-salmon-creek-hospital/index.md) (Vancouver): IRS $7.1M, CMS $9.0M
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
WHERE ein = '910567263';
```

Page: https://troveproject.com/hospitals/yakima-valley-memorial-hospital/ (updated 2026-12-10). All Washington hospitals: https://troveproject.com/hospitals/washington/. Not medical, legal, or financial advice.
