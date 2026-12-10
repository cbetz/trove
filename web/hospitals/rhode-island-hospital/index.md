# Rhode Island Hospital charity care (Providence, Rhode Island, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Rhode Island Hospital in Providence, RI reported $20.3M ($20,326,208) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $20.9M ($20,946,380) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $620K larger than the IRS Schedule H figure (3% of the larger figure).

On IRS Schedule H line 7a, Rhode Island Hospital reported $26,339,540 in gross expense (column c) minus $6,013,332 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $20,469,624 for uninsured patients (column 1) and $476,756 for insured patients (column 2).

The cost report also shows $805,541 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Rhode Island Hospital
- Location: Providence, Rhode Island
- EIN (IRS): 05-0258954
- CCN (CMS): 410007
- Ranked index position: #363 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $20,326,208
- IRS 990 Sch. H line 7a (c) gross: $26,339,540
- IRS 990 Sch. H line 7a (d) offset: $6,013,332
- IRS 990 Sch. H line 7b Medicaid (net): $43,476,752
- IRS 990 total community benefit: $215,613,813 (11.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $20,946,380
- CMS S-10 line 23 col 1 (uninsured): $20,469,624
- CMS S-10 line 23 col 2 (insured): $476,756
- CMS S-10 line 5 (DSH / provider tax): $805,541
- CMS S-10 line 30 (uncompensated care): $33,526,955
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$620,172 (3% of larger)
- Total expenses (IRS 990): $1,953,672,170
- Total operating expenses (CMS G-3): $1,896,029,560
- Home-county CDC SVI (2022): 81st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/50258954/202422279349300942/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=410007)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=50258954)

## Other ranked hospitals in Rhode Island

- [The Miriam Hospital](https://troveproject.com/hospitals/the-miriam-hospital/index.md) (Providence): IRS $8.7M, CMS $6.7M
- [Women & Infants Hospital](https://troveproject.com/hospitals/women-infants-hospital/index.md) (Providence): IRS $2.2M, CMS $3.6M
- [Newport Hospital](https://troveproject.com/hospitals/newport-hospital/index.md) (Newport): IRS $1.0M, CMS $1.8M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '050258954';
```

Page: https://troveproject.com/hospitals/rhode-island-hospital/ (updated 2026-12-10). All Rhode Island hospitals: https://troveproject.com/hospitals/rhode-island/. Not medical, legal, or financial advice.
