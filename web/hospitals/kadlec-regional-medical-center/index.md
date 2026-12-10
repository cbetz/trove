# Kadlec Regional Medical Center charity care (Richland, Washington, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Kadlec Regional Medical Center in Richland, WA reported $15.0M ($14,990,662) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $11.2M ($11,249,830) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $3.7M larger than the CMS Worksheet S-10 figure (25% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $9,570,064 for uninsured patients (column 1) and $1,679,766 for insured patients (column 2).

The cost report also shows $4,933,857 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Kadlec Regional Medical Center
- Location: Richland, Washington
- EIN (IRS): 91-0655392
- CCN (CMS): 500058
- Ranked index position: #136 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $14,990,662
- IRS 990 Sch. H line 7a (c) gross: $14,990,662
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $59,723,826
- IRS 990 total community benefit: $85,013,219 (10.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $11,249,830
- CMS S-10 line 23 col 1 (uninsured): $9,570,064
- CMS S-10 line 23 col 2 (insured): $1,679,766
- CMS S-10 line 5 (DSH / provider tax): $4,933,857
- CMS S-10 line 30 (uncompensated care): $15,106,838
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$3,740,832 (25% of larger)
- Total expenses (IRS 990): $804,873,421
- Total operating expenses (CMS G-3): $792,478,507
- Home-county CDC SVI (2022): 64th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/910655392/202333189349308883/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=500058)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=910655392)

## Other ranked hospitals in Washington

- [Harrison Medical Center](https://troveproject.com/hospitals/harrison-medical-center/index.md) (Bremerton): IRS $2.6M, CMS $6.2M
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
WHERE ein = '910655392';
```

Page: https://troveproject.com/hospitals/kadlec-regional-medical-center/ (updated 2026-12-10). All Washington hospitals: https://troveproject.com/hospitals/washington/. Not medical, legal, or financial advice.
