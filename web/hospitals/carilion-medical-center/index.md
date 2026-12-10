# Carilion Medical Center charity care (Roanoke, Virginia, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Carilion Medical Center in Roanoke, VA reported $15.7M ($15,701,863) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $8.5M ($8,523,821) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $7.2M larger than the CMS Worksheet S-10 figure (46% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,496,536 for uninsured patients (column 1) and $2,027,285 for insured patients (column 2).

The cost report also shows $4,483,772 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Carilion Medical Center
- Location: Roanoke, Virginia
- EIN (IRS): 54-0506332
- CCN (CMS): 490024
- Ranked index position: #70 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $15,701,863
- IRS 990 Sch. H line 7a (c) gross: $15,701,863
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $69,145,638 (3.9% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $8,523,821
- CMS S-10 line 23 col 1 (uninsured): $6,496,536
- CMS S-10 line 23 col 2 (insured): $2,027,285
- CMS S-10 line 5 (DSH / provider tax): $4,483,772
- CMS S-10 line 30 (uncompensated care): $23,320,229
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$7,178,042 (46% of larger)
- Total expenses (IRS 990): $1,769,567,616
- Total operating expenses (CMS G-3): $1,701,734,669
- Home-county CDC SVI (2022): 85th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/540506332/202412289349303876/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=490024)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=540506332)

## Other ranked hospitals in Virginia

- [Culpeper Memorial Hospital](https://troveproject.com/hospitals/culpeper-memorial-hospital/index.md) (Culpeper): IRS $1.4M, CMS $7.5M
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
WHERE ein = '540506332';
```

Page: https://troveproject.com/hospitals/carilion-medical-center/ (updated 2026-12-10). All Virginia hospitals: https://troveproject.com/hospitals/virginia/. Not medical, legal, or financial advice.
