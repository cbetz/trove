# Holy Rosary Healthcare charity care (Miles City, Montana, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Holy Rosary Healthcare in Miles City, MT reported $1.3M ($1,327,048) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.7M ($1,657,490) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $330K larger than the IRS Schedule H figure (20% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $775,312 for uninsured patients (column 1) and $882,178 for insured patients (column 2).

The cost report also shows $2,775,721 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Holy Rosary Healthcare
- Location: Miles City, Montana
- EIN (IRS): 81-0231792
- CCN (CMS): 271347
- Ranked index position: #413 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,327,048
- IRS 990 Sch. H line 7a (c) gross: $1,327,048
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $640,654
- IRS 990 total community benefit: $8,160,602 (12.1% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,657,490
- CMS S-10 line 23 col 1 (uninsured): $775,312
- CMS S-10 line 23 col 2 (insured): $882,178
- CMS S-10 line 5 (DSH / provider tax): $2,775,721
- CMS S-10 line 30 (uncompensated care): $2,091,622
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$330,442 (20% of larger)
- Total expenses (IRS 990): $67,693,600
- Total operating expenses (CMS G-3): $66,391,887
- Home-county CDC SVI (2022): 36th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/810231792/202313049349301761/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=271347)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=810231792)

## Other ranked hospitals in Montana

- [Bozeman Deaconess Health Services](https://troveproject.com/hospitals/bozeman-deaconess-health-services/index.md) (Bozeman): IRS $5.8M, CMS $6.9M
- [St. Peters Hospital](https://troveproject.com/hospitals/st-peters-hospital-mt/index.md) (Helena): IRS $5.2M, CMS $5.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '810231792';
```

Page: https://troveproject.com/hospitals/holy-rosary-healthcare/ (updated 2026-12-10). All Montana hospitals: https://troveproject.com/hospitals/montana/. Not medical, legal, or financial advice.
