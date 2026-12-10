# Wyoming Medical Center charity care (Casper, Wyoming, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Wyoming Medical Center in Casper, WY reported $18.8M ($18,794,700) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $23.1M ($23,126,761) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.3M larger than the IRS Schedule H figure (19% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $13,904,151 for uninsured patients (column 1) and $9,222,610 for insured patients (column 2).

The cost report also shows $4,026,151 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Wyoming Medical Center
- Location: Casper, Wyoming
- EIN (IRS): 83-0279242
- CCN (CMS): 530012
- Ranked index position: #122 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $18,794,700
- IRS 990 Sch. H line 7a (c) gross: $18,794,700
- IRS 990 Sch. H line 7b Medicaid (net): $5,793,060
- IRS 990 total community benefit: $27,508,015 (11.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $23,126,761
- CMS S-10 line 23 col 1 (uninsured): $13,904,151
- CMS S-10 line 23 col 2 (insured): $9,222,610
- CMS S-10 line 5 (DSH / provider tax): $4,026,151
- CMS S-10 line 30 (uncompensated care): $24,602,643
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): +$4,332,061 (19% of larger)
- Total expenses (IRS 990): $232,342,337
- Total operating expenses (CMS G-3): $234,080,009
- Home-county CDC SVI (2022): 40th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/830279242/202322789349300902/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=530012)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=830279242)

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '830279242';
```

Page: https://troveproject.com/hospitals/wyoming-medical-center/ (updated 2026-12-10). All Wyoming hospitals: https://troveproject.com/hospitals/wyoming/. Not medical, legal, or financial advice.
