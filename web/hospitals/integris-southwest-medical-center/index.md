# Integris Southwest Medical Center charity care (Oklahoma City, Oklahoma, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Integris Southwest Medical Center in Oklahoma City, OK reported $7.8M ($7,787,304) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $12.3M ($12,339,804) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.6M larger than the IRS Schedule H figure (37% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $11,129,982 for uninsured patients (column 1) and $1,209,822 for insured patients (column 2).

The cost report also shows $19,369,497 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Integris Southwest Medical Center
- Location: Oklahoma City, Oklahoma
- EIN (IRS): 73-1089149
- CCN (CMS): 370106
- Ranked index position: #113 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $7,787,304
- IRS 990 Sch. H line 7a (c) gross: $7,787,304
- IRS 990 Sch. H line 7b Medicaid (net): $14,285,299
- IRS 990 total community benefit: $26,349,234 (8.6% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $12,339,804
- CMS S-10 line 23 col 1 (uninsured): $11,129,982
- CMS S-10 line 23 col 2 (insured): $1,209,822
- CMS S-10 line 5 (DSH / provider tax): $19,369,497
- CMS S-10 line 30 (uncompensated care): $14,795,819
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$4,552,500 (37% of larger)
- Total expenses (IRS 990): $304,637,122
- Total operating expenses (CMS G-3): $303,847,694
- Home-county CDC SVI (2022): 84th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/731089149/202421369349317902/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=370106)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=731089149)

## Other ranked hospitals in Oklahoma

- [Saint Francis Hospital](https://troveproject.com/hospitals/saint-francis-hospital-ok/index.md) (Tulsa): IRS $38.4M, CMS $30.8M
- [St. John Medical Center](https://troveproject.com/hospitals/st-john-medical-center/index.md) (Tulsa): IRS $13.0M, CMS $19.3M
- [Integris Baptist Medical Center](https://troveproject.com/hospitals/integris-baptist-medical-center/index.md) (Oklahoma City): IRS $20.3M, CMS $22.2M
- [Integris Health Edmond](https://troveproject.com/hospitals/integris-health-edmond/index.md) (Edmond): IRS $1.1M, CMS $2.4M
- [St. John Broken Arrow](https://troveproject.com/hospitals/st-john-broken-arrow/index.md) (Broken Arrow): IRS $2.2M, CMS $3.1M
- [Jane Phillips Medical Center](https://troveproject.com/hospitals/jane-phillips-medical-center/index.md) (Bartlesville): IRS $2.8M, CMS $3.7M
- [St. John Owasso](https://troveproject.com/hospitals/st-john-owasso/index.md) (Owasso): IRS $1.3M, CMS $1.8M
- [St John Sapulpa](https://troveproject.com/hospitals/st-john-sapulpa/index.md) (Sapulpa): IRS $1.0M, CMS $1.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '731089149';
```

Page: https://troveproject.com/hospitals/integris-southwest-medical-center/ (updated 2026-12-10). All Oklahoma hospitals: https://troveproject.com/hospitals/oklahoma/. Not medical, legal, or financial advice.
