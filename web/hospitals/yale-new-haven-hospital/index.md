# Yale New Haven Hospital charity care (New Haven, Connecticut, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Yale New Haven Hospital in New Haven, CT reported $113.1M ($113,100,512) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $35.6M ($35,568,680) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $77.5M larger than the CMS Worksheet S-10 figure (69% of the larger figure).

On IRS Schedule H line 7a, Yale New Haven Hospital reported $257,262,512 in gross expense (column c) minus $144,162,000 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $30,287,094 for uninsured patients (column 1) and $5,281,586 for insured patients (column 2).

The cost report also shows −$71,469,000 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Yale New Haven Hospital
- Location: New Haven, Connecticut
- EIN (IRS): 06-0646652
- CCN (CMS): 070022
- Ranked index position: #1 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $113,100,512
- IRS 990 Sch. H line 7a (c) gross: $257,262,512
- IRS 990 Sch. H line 7a (d) offset: $144,162,000
- IRS 990 Sch. H line 7b Medicaid (net): $374,004,964
- IRS 990 total community benefit: $618,171,998 (15.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $35,568,680
- CMS S-10 line 23 col 1 (uninsured): $30,287,094
- CMS S-10 line 23 col 2 (insured): $5,281,586
- CMS S-10 line 5 (DSH / provider tax): −$71,469,000
- CMS S-10 line 30 (uncompensated care): $58,874,879
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): −$77,531,832 (69% of larger)
- Total expenses (IRS 990): $4,112,468,772
- Total operating expenses (CMS G-3): $4,113,794,015

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/60646652/202422269349301652/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=070022)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=60646652)

## Other ranked hospitals in Connecticut

- [Greenwich Hospital](https://troveproject.com/hospitals/greenwich-hospital/index.md) (Greenwich): IRS $23.6M, CMS $4.0M
- [Lawrence & Memorial Hospital](https://troveproject.com/hospitals/lawrence-memorial-hospital/index.md) (New London): IRS $21.1M, CMS $4.8M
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
WHERE ein = '060646652';
```

Page: https://troveproject.com/hospitals/yale-new-haven-hospital/ (updated 2026-12-10). All Connecticut hospitals: https://troveproject.com/hospitals/connecticut/. Not medical, legal, or financial advice.
