# Flagstaff Medical Center charity care (Flagstaff, Arizona, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Flagstaff Medical Center in Flagstaff, AZ reported $22.0M ($22,038,012) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $7.4M ($7,389,979) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $14.6M larger than the CMS Worksheet S-10 figure (66% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $6,528,522 for uninsured patients (column 1) and $861,457 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Flagstaff Medical Center
- Location: Flagstaff, Arizona
- EIN (IRS): 86-0110232
- CCN (CMS): 030023
- Ranked index position: #23 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $22,038,012
- IRS 990 Sch. H line 7a (c) gross: $22,038,012
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $85,095,868
- IRS 990 total community benefit: $109,423,484 (22.6% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $7,389,979
- CMS S-10 line 23 col 1 (uninsured): $6,528,522
- CMS S-10 line 23 col 2 (insured): $861,457
- CMS S-10 line 30 (uncompensated care): $8,706,671
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$14,648,033 (66% of larger)
- Total expenses (IRS 990): $484,067,899
- Total operating expenses (CMS G-3): $481,917,899
- Home-county CDC SVI (2022): 80th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/860110232/202421359349314017/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=030023)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=860110232)

## Other ranked hospitals in Arizona

- [Western Regional Medical Center](https://troveproject.com/hospitals/western-regional-medical-center/index.md) (Goodyear): IRS $1.1M, CMS $18.1M
- [Tucson Medical Center](https://troveproject.com/hospitals/tucson-medical-center/index.md) (Tucson): IRS $1.0M, CMS $10.4M
- [Verde Valley Medical Center](https://troveproject.com/hospitals/verde-valley-medical-center/index.md) (Cottonwood): IRS $10.2M, CMS $3.5M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '860110232';
```

Page: https://troveproject.com/hospitals/flagstaff-medical-center/ (updated 2026-12-10). All Arizona hospitals: https://troveproject.com/hospitals/arizona/. Not medical, legal, or financial advice.
