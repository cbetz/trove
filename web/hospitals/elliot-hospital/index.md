# Elliot Hospital charity care (Manchester, New Hampshire, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Elliot Hospital in Manchester, NH reported $9.3M ($9,259,419) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $16.5M ($16,507,237) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $7.2M larger than the IRS Schedule H figure (44% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $9,811,653 for uninsured patients (column 1) and $6,695,584 for insured patients (column 2).

The cost report also shows $23,425,858 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Elliot Hospital
- Location: Manchester, New Hampshire
- EIN (IRS): 02-0232673
- CCN (CMS): 300012
- Ranked index position: #68 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $9,259,419
- IRS 990 Sch. H line 7a (c) gross: $9,259,419
- IRS 990 Sch. H line 7b Medicaid (net): $51,632,133
- IRS 990 total community benefit: $83,725,506 (14.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $16,507,237
- CMS S-10 line 23 col 1 (uninsured): $9,811,653
- CMS S-10 line 23 col 2 (insured): $6,695,584
- CMS S-10 line 5 (DSH / provider tax): $23,425,858
- CMS S-10 line 30 (uncompensated care): $21,468,211
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$7,247,818 (44% of larger)
- Total expenses (IRS 990): $580,261,281
- Total operating expenses (CMS G-3): $564,995,806
- Home-county CDC SVI (2022): 22nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/20232673/202431289349303413/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=300012)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=20232673)

## Other ranked hospitals in New Hampshire

- [Mary Hitchcock Memorial Hosp](https://troveproject.com/hospitals/mary-hitchcock-memorial-hosp/index.md) (Lebanon): IRS $7.4M, CMS $14.0M
- [Concord Hospital  Inc.](https://troveproject.com/hospitals/concord-hospital-inc/index.md) (Concord): IRS $2.0M, CMS $7.3M
- [Southern Nh Medical Center](https://troveproject.com/hospitals/southern-nh-medical-center/index.md) (Nashua): IRS $1.6M, CMS $6.0M
- [Cheshire Medical Center](https://troveproject.com/hospitals/cheshire-medical-center/index.md) (Keene): IRS $2.3M, CMS $4.2M
- [Valley Regional Hospital](https://troveproject.com/hospitals/valley-regional-hospital/index.md) (Claremont): IRS $1.9M, CMS $1.2M
- [Catholic Medical Center](https://troveproject.com/hospitals/catholic-medical-center/index.md) (Manchester): IRS $5.8M, CMS $6.2M
- [St. Joseph Hospital](https://troveproject.com/hospitals/st-joseph-hospital-nh/index.md) (Nashua): IRS $1.4M, CMS $1.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '020232673';
```

Page: https://troveproject.com/hospitals/elliot-hospital/ (updated 2026-12-10). All New Hampshire hospitals: https://troveproject.com/hospitals/new-hampshire/. Not medical, legal, or financial advice.
