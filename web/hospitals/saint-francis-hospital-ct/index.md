# Saint Francis Hospital charity care (Hartford, Connecticut, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Saint Francis Hospital in Hartford, CT reported $3.9M ($3,890,152) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.9M ($5,939,227) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.0M larger than the IRS Schedule H figure (34% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,298,242 for uninsured patients (column 1) and $1,640,985 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Saint Francis Hospital
- Location: Hartford, Connecticut
- EIN (IRS): 06-0646813
- CCN (CMS): 070002
- Ranked index position: #203 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,890,152
- IRS 990 Sch. H line 7a (c) gross: $3,890,152
- IRS 990 Sch. H line 7b Medicaid (net): $67,237,528
- IRS 990 total community benefit: $99,796,785 (10.8% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $5,939,227
- CMS S-10 line 23 col 1 (uninsured): $4,298,242
- CMS S-10 line 23 col 2 (insured): $1,640,985
- CMS S-10 line 30 (uncompensated care): $13,020,871
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$2,049,075 (34% of larger)
- Total expenses (IRS 990): $927,365,993
- Total operating expenses (CMS G-3): $908,524,578

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/60646813/202422189349300707/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=070002)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=60646813)

## Other ranked hospitals in Connecticut

- [Yale New Haven Hospital](https://troveproject.com/hospitals/yale-new-haven-hospital/index.md) (New Haven): IRS $113.1M, CMS $35.6M
- [Greenwich Hospital](https://troveproject.com/hospitals/greenwich-hospital/index.md) (Greenwich): IRS $23.6M, CMS $4.0M
- [Lawrence & Memorial Hospital](https://troveproject.com/hospitals/lawrence-memorial-hospital/index.md) (New London): IRS $21.1M, CMS $4.8M
- [Bridgeport Hospital](https://troveproject.com/hospitals/bridgeport-hospital/index.md) (Bridgeport): IRS $32.7M, CMS $19.5M
- [St. Vincents Medical Center](https://troveproject.com/hospitals/st-vincents-medical-center/index.md) (Bridgeport): IRS $12.0M, CMS $11.1M
- [The Griffin Hospital](https://troveproject.com/hospitals/the-griffin-hospital/index.md) (Derby): IRS $2.2M, CMS $1.6M
- [Middlesex Hospital](https://troveproject.com/hospitals/middlesex-hospital/index.md) (Middletown): IRS $1.6M, CMS $1.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '060646813';
```

Page: https://troveproject.com/hospitals/saint-francis-hospital-ct/ (updated 2026-12-10). All Connecticut hospitals: https://troveproject.com/hospitals/connecticut/. Not medical, legal, or financial advice.
