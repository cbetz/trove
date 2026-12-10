# Culpeper Memorial Hospital charity care (Culpeper, Virginia, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Culpeper Memorial Hospital in Culpeper, VA reported $1.4M ($1,439,448) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.5M ($7,506,258) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $6.1M larger than the IRS Schedule H figure (81% of the larger figure).

On IRS Schedule H line 7a, Culpeper Memorial Hospital reported $5,530,964 in gross expense (column c) minus $4,091,516 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $7,262,148 for uninsured patients (column 1) and $244,110 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Culpeper Memorial Hospital
- Location: Culpeper, Virginia
- EIN (IRS): 54-0622371
- CCN (CMS): 490019
- Ranked index position: #85 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,439,448
- IRS 990 Sch. H line 7a (c) gross: $5,530,964
- IRS 990 Sch. H line 7a (d) offset: $4,091,516
- IRS 990 Sch. H line 7b Medicaid (net): $699,159
- IRS 990 total community benefit: $2,287,285 (1.6% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $7,506,258
- CMS S-10 line 23 col 1 (uninsured): $7,262,148
- CMS S-10 line 23 col 2 (insured): $244,110
- CMS S-10 line 30 (uncompensated care): $9,673,849
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$6,066,810 (81% of larger)
- Total expenses (IRS 990): $146,065,021
- Total operating expenses (CMS G-3): $139,557,143
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/540622371/202441369349308404/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=490019)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=540622371)

## Other ranked hospitals in Virginia

- [Carilion Medical Center](https://troveproject.com/hospitals/carilion-medical-center/index.md) (Roanoke): IRS $15.7M, CMS $8.5M
- [Sentara Northern Virginia Med Ctr](https://troveproject.com/hospitals/sentara-northern-virginia-med-ctr/index.md) (Woodbridge): IRS $7.6M, CMS $11.7M
- [Sentara Rmh Medical Center](https://troveproject.com/hospitals/sentara-rmh-medical-center/index.md) (Harrisonburg): IRS $7.6M, CMS $10.1M
- [Sentara Princess Anne Hospital](https://troveproject.com/hospitals/sentara-princess-anne-hospital/index.md) (Virginia Beach): IRS $4.0M, CMS $6.5M
- [Sentara Martha Jefferson Hospital](https://troveproject.com/hospitals/sentara-martha-jefferson-hospital/index.md) (Charlottesville): IRS $4.5M, CMS $5.7M
- [Halifax Regional Hospital](https://troveproject.com/hospitals/halifax-regional-hospital/index.md) (South Boston): IRS $1.6M, CMS $2.3M
- [Southside Community Hospital](https://troveproject.com/hospitals/southside-community-hospital/index.md) (Farmville): IRS $1.7M, CMS $2.2M
- [Johnston Memorial Hospital](https://troveproject.com/hospitals/johnston-memorial-hospital/index.md) (Abingdon): IRS $2.2M, CMS $2.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '540622371';
```

Page: https://troveproject.com/hospitals/culpeper-memorial-hospital/ (updated 2026-12-10). All Virginia hospitals: https://troveproject.com/hospitals/virginia/. Not medical, legal, or financial advice.
