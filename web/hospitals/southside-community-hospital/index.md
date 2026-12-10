# Southside Community Hospital charity care (Farmville, Virginia, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Southside Community Hospital in Farmville, VA reported $1.7M ($1,692,527) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.2M ($2,196,621) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $504K larger than the IRS Schedule H figure (23% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,816,801 for uninsured patients (column 1) and $379,820 for insured patients (column 2).

The cost report also shows $91,619 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Southside Community Hospital
- Location: Farmville, Virginia
- EIN (IRS): 54-0555201
- CCN (CMS): 490090
- Ranked index position: #380 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,692,527
- IRS 990 Sch. H line 7a (c) gross: $1,692,527
- IRS 990 total community benefit: $1,804,512 (1.7% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $2,196,621
- CMS S-10 line 23 col 1 (uninsured): $1,816,801
- CMS S-10 line 23 col 2 (insured): $379,820
- CMS S-10 line 5 (DSH / provider tax): $91,619
- CMS S-10 line 30 (uncompensated care): $3,002,652
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$504,094 (23% of larger)
- Total expenses (IRS 990): $105,193,220
- Total operating expenses (CMS G-3): $105,193,219
- Home-county CDC SVI (2022): 61st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/540555201/202343189349307174/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=490090)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=540555201)

## Other ranked hospitals in Virginia

- [Carilion Medical Center](https://troveproject.com/hospitals/carilion-medical-center/index.md) (Roanoke): IRS $15.7M, CMS $8.5M
- [Culpeper Memorial Hospital](https://troveproject.com/hospitals/culpeper-memorial-hospital/index.md) (Culpeper): IRS $1.4M, CMS $7.5M
- [Sentara Northern Virginia Med Ctr](https://troveproject.com/hospitals/sentara-northern-virginia-med-ctr/index.md) (Woodbridge): IRS $7.6M, CMS $11.7M
- [Sentara Rmh Medical Center](https://troveproject.com/hospitals/sentara-rmh-medical-center/index.md) (Harrisonburg): IRS $7.6M, CMS $10.1M
- [Sentara Princess Anne Hospital](https://troveproject.com/hospitals/sentara-princess-anne-hospital/index.md) (Virginia Beach): IRS $4.0M, CMS $6.5M
- [Sentara Martha Jefferson Hospital](https://troveproject.com/hospitals/sentara-martha-jefferson-hospital/index.md) (Charlottesville): IRS $4.5M, CMS $5.7M
- [Halifax Regional Hospital](https://troveproject.com/hospitals/halifax-regional-hospital/index.md) (South Boston): IRS $1.6M, CMS $2.3M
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
WHERE ein = '540555201';
```

Page: https://troveproject.com/hospitals/southside-community-hospital/ (updated 2026-12-10). All Virginia hospitals: https://troveproject.com/hospitals/virginia/. Not medical, legal, or financial advice.
