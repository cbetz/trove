# Sentara Northern Virginia Med Ctr charity care (Woodbridge, Virginia, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Sentara Northern Virginia Med Ctr in Woodbridge, VA reported $7.6M ($7,580,685) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $11.7M ($11,747,410) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.2M larger than the IRS Schedule H figure (35% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $10,659,115 for uninsured patients (column 1) and $1,088,295 for insured patients (column 2).

The cost report also shows $27,225,036 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Sentara Northern Virginia Med Ctr
- Location: Woodbridge, Virginia
- EIN (IRS): 54-0853898
- CCN (CMS): 490113
- Ranked index position: #128 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,580,685
- IRS 990 Sch. H line 7a (c) gross: $7,580,685
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $14,989,550 (5.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $11,747,410
- CMS S-10 line 23 col 1 (uninsured): $10,659,115
- CMS S-10 line 23 col 2 (insured): $1,088,295
- CMS S-10 line 5 (DSH / provider tax): $27,225,036
- CMS S-10 line 30 (uncompensated care): $17,655,336
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$4,166,725 (35% of larger)
- Total expenses (IRS 990): $300,035,251
- Total operating expenses (CMS G-3): $298,599,621
- Home-county CDC SVI (2022): 41st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/540853898/202333109349302138/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=490113)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=540853898)

## Other ranked hospitals in Virginia

- [Carilion Medical Center](https://troveproject.com/hospitals/carilion-medical-center/index.md) (Roanoke): IRS $15.7M, CMS $8.5M
- [Culpeper Memorial Hospital](https://troveproject.com/hospitals/culpeper-memorial-hospital/index.md) (Culpeper): IRS $1.4M, CMS $7.5M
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
WHERE ein = '540853898';
```

Page: https://troveproject.com/hospitals/sentara-northern-virginia-med-ctr/ (updated 2026-12-10). All Virginia hospitals: https://troveproject.com/hospitals/virginia/. Not medical, legal, or financial advice.
