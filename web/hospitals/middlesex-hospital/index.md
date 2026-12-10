# Middlesex Hospital charity care (Middletown, Connecticut, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Middlesex Hospital in Middletown, CT reported $1.6M ($1,551,780) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.8M ($1,822,298) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $271K larger than the IRS Schedule H figure (15% of the larger figure).

On IRS Schedule H line 7a, Middlesex Hospital reported $5,709,372 in gross expense (column c) minus $4,157,592 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $663,933 for uninsured patients (column 1) and $1,158,365 for insured patients (column 2).

The cost report also shows $26,274,084 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Middlesex Hospital
- Location: Middletown, Connecticut
- EIN (IRS): 06-0646718
- CCN (CMS): 070020
- Ranked index position: #429 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,551,780
- IRS 990 Sch. H line 7a (c) gross: $5,709,372
- IRS 990 Sch. H line 7a (d) offset: $4,157,592
- IRS 990 Sch. H line 7b Medicaid (net): $33,726,062
- IRS 990 total community benefit: $70,813,446 (14.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,822,298
- CMS S-10 line 23 col 1 (uninsured): $663,933
- CMS S-10 line 23 col 2 (insured): $1,158,365
- CMS S-10 line 5 (DSH / provider tax): $26,274,084
- CMS S-10 line 30 (uncompensated care): $4,303,441
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$270,518 (15% of larger)
- Total expenses (IRS 990): $485,711,932
- Total operating expenses (CMS G-3): $485,733,000

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/60646718/202442209349301439/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=070020)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=60646718)

## Other ranked hospitals in Connecticut

- [Yale New Haven Hospital](https://troveproject.com/hospitals/yale-new-haven-hospital/index.md) (New Haven): IRS $113.1M, CMS $35.6M
- [Greenwich Hospital](https://troveproject.com/hospitals/greenwich-hospital/index.md) (Greenwich): IRS $23.6M, CMS $4.0M
- [Lawrence & Memorial Hospital](https://troveproject.com/hospitals/lawrence-memorial-hospital/index.md) (New London): IRS $21.1M, CMS $4.8M
- [Bridgeport Hospital](https://troveproject.com/hospitals/bridgeport-hospital/index.md) (Bridgeport): IRS $32.7M, CMS $19.5M
- [Saint Francis Hospital](https://troveproject.com/hospitals/saint-francis-hospital-ct/index.md) (Hartford): IRS $3.9M, CMS $5.9M
- [St. Vincents Medical Center](https://troveproject.com/hospitals/st-vincents-medical-center/index.md) (Bridgeport): IRS $12.0M, CMS $11.1M
- [The Griffin Hospital](https://troveproject.com/hospitals/the-griffin-hospital/index.md) (Derby): IRS $2.2M, CMS $1.6M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '060646718';
```

Page: https://troveproject.com/hospitals/middlesex-hospital/ (updated 2026-12-10). All Connecticut hospitals: https://troveproject.com/hospitals/connecticut/. Not medical, legal, or financial advice.
