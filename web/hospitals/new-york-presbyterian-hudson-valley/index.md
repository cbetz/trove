# New York Presbyterian Hudson Valley charity care (Cortlandt Manor, New York, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), New York Presbyterian Hudson Valley in Cortlandt Manor, NY reported $4.0M ($3,963,614) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.0M ($4,968,029) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.0M larger than the IRS Schedule H figure (20% of the larger figure).

On IRS Schedule H line 7a, New York Presbyterian Hudson Valley reported $4,208,408 in gross expense (column c) minus $244,794 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $2,654,034 for uninsured patients (column 1) and $2,313,995 for insured patients (column 2).

The cost report also shows $902,593 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: New York Presbyterian Hudson Valley
- Location: Cortlandt Manor, New York
- EIN (IRS): 13-1740120
- CCN (CMS): 330267
- Ranked index position: #306 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,963,614
- IRS 990 Sch. H line 7a (c) gross: $4,208,408
- IRS 990 Sch. H line 7a (d) offset: $244,794
- IRS 990 Sch. H line 7b Medicaid (net): $20,166,879
- IRS 990 total community benefit: $45,260,865 (16.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $4,968,029
- CMS S-10 line 23 col 1 (uninsured): $2,654,034
- CMS S-10 line 23 col 2 (insured): $2,313,995
- CMS S-10 line 5 (DSH / provider tax): $902,593
- CMS S-10 line 30 (uncompensated care): $8,399,416
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,004,415 (20% of larger)
- Total expenses (IRS 990): $277,273,487
- Total operating expenses (CMS G-3): $273,016,000
- Home-county CDC SVI (2022): 67th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/131740120/202323189349309877/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=330267)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=131740120)

## Other ranked hospitals in New York

- [Long Island Jewish Medical Center](https://troveproject.com/hospitals/long-island-jewish-medical-center/index.md) (New Hyde Park): IRS $73.0M, CMS $36.9M
- [North Shore University Hospital](https://troveproject.com/hospitals/north-shore-university-hospital/index.md) (Manhasset): IRS $58.9M, CMS $26.9M
- [Maimonides Medical Center](https://troveproject.com/hospitals/maimonides-medical-center/index.md) (Brooklyn): IRS $45.9M, CMS $20.1M
- [Lenox Hill Hospital](https://troveproject.com/hospitals/lenox-hill-hospital/index.md) (New York): IRS $40.7M, CMS $22.0M
- [Montefiore Medical Center](https://troveproject.com/hospitals/montefiore-medical-center/index.md) (Bronx): IRS $38.9M, CMS $24.0M
- [Nyu Langone Hospitals](https://troveproject.com/hospitals/nyu-langone-hospitals/index.md) (New York): IRS $77.0M, CMS $89.3M
- [South Shore University Hospital](https://troveproject.com/hospitals/south-shore-university-hospital/index.md) (Bay Shore): IRS $23.6M, CMS $13.7M
- [Sbh Health System](https://troveproject.com/hospitals/sbh-health-system/index.md) (Bronx): IRS $3.5M, CMS $12.4M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '131740120';
```

Page: https://troveproject.com/hospitals/new-york-presbyterian-hudson-valley/ (updated 2026-12-10). All New York hospitals: https://troveproject.com/hospitals/new-york/. Not medical, legal, or financial advice.
