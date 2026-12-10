# Sibley Memorial Hospital charity care (Washington, District of Columbia, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Sibley Memorial Hospital in Washington, DC reported $3.9M ($3,883,671) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.9M ($5,897,379) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.0M larger than the IRS Schedule H figure (34% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $3,239,640 for uninsured patients (column 1) and $2,657,739 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Sibley Memorial Hospital
- Location: Washington, District of Columbia
- EIN (IRS): 53-0196602
- CCN (CMS): 090005
- Ranked index position: #208 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,883,671
- IRS 990 Sch. H line 7a (c) gross: $3,883,671
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $7,634,484
- IRS 990 total community benefit: $31,609,884 (6.1% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $5,897,379
- CMS S-10 line 23 col 1 (uninsured): $3,239,640
- CMS S-10 line 23 col 2 (insured): $2,657,739
- CMS S-10 line 30 (uncompensated care): $8,498,523
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$2,013,708 (34% of larger)
- Total expenses (IRS 990): $520,156,222
- Total operating expenses (CMS G-3): $516,232,745
- Home-county CDC SVI (2022): 63rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/530196602/202411319349300636/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=090005)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=530196602)

## Other ranked hospitals in District of Columbia

- [Washington Hospital Center](https://troveproject.com/hospitals/washington-hospital-center/index.md) (Washington): IRS $15.6M, CMS $24.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '530196602';
```

Page: https://troveproject.com/hospitals/sibley-memorial-hospital/ (updated 2026-12-10). All District of Columbia hospitals: https://troveproject.com/hospitals/district-of-columbia/. Not medical, legal, or financial advice.
