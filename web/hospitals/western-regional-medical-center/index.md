# Western Regional Medical Center charity care (Goodyear, Arizona, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Western Regional Medical Center in Goodyear, AZ reported $1.1M ($1,133,892) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $18.1M ($18,050,546) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $16.9M larger than the IRS Schedule H figure (94% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into not reported for uninsured patients (column 1) and $18,050,546 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Western Regional Medical Center
- Location: Goodyear, Arizona
- EIN (IRS): 32-0197974
- CCN (CMS): 030138
- Ranked index position: #18 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,133,892
- IRS 990 Sch. H line 7a (c) gross: $1,133,892
- IRS 990 Sch. H line 7b Medicaid (net): $1,280,894
- IRS 990 total community benefit: $4,466,224 (3.3% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $18,050,546
- CMS S-10 line 23 col 2 (insured): $18,050,546
- CMS S-10 line 30 (uncompensated care): $18,464,191
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$16,916,654 (94% of larger)
- Total expenses (IRS 990): $134,761,934
- Total operating expenses (CMS G-3): $137,364,298
- Home-county CDC SVI (2022): 71st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/320197974/202422269349302102/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=030138)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=320197974)

## Other ranked hospitals in Arizona

- [Flagstaff Medical Center](https://troveproject.com/hospitals/flagstaff-medical-center/index.md) (Flagstaff): IRS $22.0M, CMS $7.4M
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
WHERE ein = '320197974';
```

Page: https://troveproject.com/hospitals/western-regional-medical-center/ (updated 2026-12-10). All Arizona hospitals: https://troveproject.com/hospitals/arizona/. Not medical, legal, or financial advice.
