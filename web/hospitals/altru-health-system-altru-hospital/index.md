# Altru Health System-Altru Hospital charity care (Grand Forks, North Dakota, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Altru Health System-Altru Hospital in Grand Forks, ND reported $2.6M ($2,648,665) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $2.0M ($1,978,763) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $670K larger than the CMS Worksheet S-10 figure (25% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,412,588 for uninsured patients (column 1) and $566,175 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Altru Health System-Altru Hospital
- Location: Grand Forks, North Dakota
- EIN (IRS): 45-0310462
- CCN (CMS): 350019
- Ranked index position: #352 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,648,665
- IRS 990 Sch. H line 7a (c) gross: $2,648,665
- IRS 990 Sch. H line 7b Medicaid (net): $4,195,719
- IRS 990 total community benefit: $9,491,757 (1.6% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,978,763
- CMS S-10 line 23 col 1 (uninsured): $1,412,588
- CMS S-10 line 23 col 2 (insured): $566,175
- CMS S-10 line 30 (uncompensated care): $4,733,404
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: as submitted
- Difference (CMS − IRS): −$669,902 (25% of larger)
- Total expenses (IRS 990): $611,873,795
- Total operating expenses (CMS G-3): $611,237,291
- Home-county CDC SVI (2022): 32nd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/450310462/202333189349306098/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=350019)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=450310462)

## Other ranked hospitals in North Dakota

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-nd/index.md) (Williston): IRS $2.7M, CMS $6.9M
- [St Josephs Hospital & Health Ctr](https://troveproject.com/hospitals/st-josephs-hospital-health-ctr/index.md) (Dickinson): IRS $1.5M, CMS $4.1M
- [Innovis Health](https://troveproject.com/hospitals/innovis-health/index.md) (Fargo): IRS $3.0M, CMS $3.0M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '450310462';
```

Page: https://troveproject.com/hospitals/altru-health-system-altru-hospital/ (updated 2026-12-10). All North Dakota hospitals: https://troveproject.com/hospitals/north-dakota/. Not medical, legal, or financial advice.
