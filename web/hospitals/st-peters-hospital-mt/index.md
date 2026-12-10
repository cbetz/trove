# St. Peters Hospital charity care (Helena, Montana, TY2022)

For tax year 2022 (fiscal period ending 2023-05-31), St. Peters Hospital in Helena, MT reported $5.2M ($5,199,080) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.3M ($5,273,286) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $74K larger than the IRS Schedule H figure (1% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,782,355 for uninsured patients (column 1) and $2,490,931 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Peters Hospital
- Location: Helena, Montana
- EIN (IRS): 81-0233121
- CCN (CMS): 270003
- Ranked index position: #468 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $5,199,080
- IRS 990 Sch. H line 7a (c) gross: $5,199,080
- IRS 990 Sch. H line 7b Medicaid (net): $7,529,796
- IRS 990 total community benefit: $38,214,444 (11.8% of 990 expenses)
- IRS 990 tax period: 2022-06-01 to 2023-05-31
- CMS S-10 line 23 col 3 (total): $5,273,286
- CMS S-10 line 23 col 1 (uninsured): $2,782,355
- CMS S-10 line 23 col 2 (insured): $2,490,931
- CMS S-10 line 30 (uncompensated care): $9,853,255
- CMS cost report period: 2022-06-01 to 2023-05-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$74,206 (1% of larger)
- Total expenses (IRS 990): $322,501,180
- Total operating expenses (CMS G-3): $320,462,842
- Home-county CDC SVI (2022): 19th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/810233121/202401039349301995/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=270003)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=810233121)

## Other ranked hospitals in Montana

- [Bozeman Deaconess Health Services](https://troveproject.com/hospitals/bozeman-deaconess-health-services/index.md) (Bozeman): IRS $5.8M, CMS $6.9M
- [Holy Rosary Healthcare](https://troveproject.com/hospitals/holy-rosary-healthcare/index.md) (Miles City): IRS $1.3M, CMS $1.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '810233121';
```

Page: https://troveproject.com/hospitals/st-peters-hospital-mt/ (updated 2026-12-10). All Montana hospitals: https://troveproject.com/hospitals/montana/. Not medical, legal, or financial advice.
