# Lawrence & Memorial Hospital charity care (New London, Connecticut, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Lawrence & Memorial Hospital in New London, CT reported $21.1M ($21,089,082) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.8M ($4,783,389) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $16.3M larger than the CMS Worksheet S-10 figure (77% of the larger figure).

On IRS Schedule H line 7a, Lawrence & Memorial Hospital reported $32,103,082 in gross expense (column c) minus $11,014,000 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $3,439,993 for uninsured patients (column 1) and $1,343,396 for insured patients (column 2).

The cost report also shows −$16,316,000 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Lawrence & Memorial Hospital
- Location: New London, Connecticut
- EIN (IRS): 06-0646704
- CCN (CMS): 070007
- Ranked index position: #19 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $21,089,082
- IRS 990 Sch. H line 7a (c) gross: $32,103,082
- IRS 990 Sch. H line 7a (d) offset: $11,014,000
- IRS 990 Sch. H line 7b Medicaid (net): $31,396,923
- IRS 990 total community benefit: $85,368,011 (18.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $4,783,389
- CMS S-10 line 23 col 1 (uninsured): $3,439,993
- CMS S-10 line 23 col 2 (insured): $1,343,396
- CMS S-10 line 5 (DSH / provider tax): −$16,316,000
- CMS S-10 line 30 (uncompensated care): $8,746,761
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$16,305,693 (77% of larger)
- Total expenses (IRS 990): $464,752,849
- Total operating expenses (CMS G-3): $468,963,139

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/60646704/202402269349301765/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=070007)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=60646704)

## Other ranked hospitals in Connecticut

- [Yale New Haven Hospital](https://troveproject.com/hospitals/yale-new-haven-hospital/index.md) (New Haven): IRS $113.1M, CMS $35.6M
- [Greenwich Hospital](https://troveproject.com/hospitals/greenwich-hospital/index.md) (Greenwich): IRS $23.6M, CMS $4.0M
- [Bridgeport Hospital](https://troveproject.com/hospitals/bridgeport-hospital/index.md) (Bridgeport): IRS $32.7M, CMS $19.5M
- [Saint Francis Hospital](https://troveproject.com/hospitals/saint-francis-hospital-ct/index.md) (Hartford): IRS $3.9M, CMS $5.9M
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
WHERE ein = '060646704';
```

Page: https://troveproject.com/hospitals/lawrence-memorial-hospital/ (updated 2026-12-10). All Connecticut hospitals: https://troveproject.com/hospitals/connecticut/. Not medical, legal, or financial advice.
