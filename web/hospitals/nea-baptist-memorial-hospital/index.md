# Nea Baptist Memorial Hospital charity care (Jonesboro, Arkansas, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Nea Baptist Memorial Hospital in Jonesboro, AR reported $6.5M ($6,475,006) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.8M ($4,826,729) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.6M larger than the CMS Worksheet S-10 figure (25% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,823,099 for uninsured patients (column 1) and $3,630 for insured patients (column 2).

The cost report also shows $16,352,236 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Nea Baptist Memorial Hospital
- Location: Jonesboro, Arkansas
- EIN (IRS): 26-1214372
- CCN (CMS): 040118
- Ranked index position: #241 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,475,006
- IRS 990 Sch. H line 7a (c) gross: $6,475,006
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $4,174,754
- IRS 990 total community benefit: $26,628,566 (10.6% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $4,826,729
- CMS S-10 line 23 col 1 (uninsured): $4,823,099
- CMS S-10 line 23 col 2 (insured): $3,630
- CMS S-10 line 5 (DSH / provider tax): $16,352,236
- CMS S-10 line 30 (uncompensated care): $6,837,906
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,648,277 (25% of larger)
- Total expenses (IRS 990): $251,683,694
- Total operating expenses (CMS G-3): $248,783,578
- Home-county CDC SVI (2022): 72nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/261214372/202442279349304254/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=040118)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=261214372)

## Other ranked hospitals in Arkansas

- [St Bernards Medical Center](https://troveproject.com/hospitals/st-bernards-medical-center/index.md) (Jonesboro): IRS $10.0M, CMS $15.8M
- [Bhmc-Conway](https://troveproject.com/hospitals/bhmc-conway/index.md) (Conway): IRS $1.5M, CMS $3.7M
- [Jefferson Regional Medical Center](https://troveproject.com/hospitals/jefferson-regional-medical-center/index.md) (Pine Bluff): IRS $2.7M, CMS $1.3M
- [Baxter Regional Medical Center](https://troveproject.com/hospitals/baxter-regional-medical-center/index.md) (Mountain Home): IRS $1.8M, CMS $1.1M
- [Washington Regional Medical Center](https://troveproject.com/hospitals/washington-regional-medical-center/index.md) (Fayetteville): IRS $8.6M, CMS $8.1M
- [Bmh-Crittenden](https://troveproject.com/hospitals/bmh-crittenden/index.md) (West Memphis): IRS $2.1M, CMS $1.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '261214372';
```

Page: https://troveproject.com/hospitals/nea-baptist-memorial-hospital/ (updated 2026-12-10). All Arkansas hospitals: https://troveproject.com/hospitals/arkansas/. Not medical, legal, or financial advice.
