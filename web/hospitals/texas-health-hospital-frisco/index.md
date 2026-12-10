# Texas Health Hospital Frisco charity care (Frisco, Texas, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Texas Health Hospital Frisco in Frisco, TX reported $3.8M ($3,807,846) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.2M ($5,183,066) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.4M larger than the IRS Schedule H figure (27% of the larger figure).

On IRS Schedule H line 7a, Texas Health Hospital Frisco reported $3,964,008 in gross expense (column c) minus $156,162 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $4,460,289 for uninsured patients (column 1) and $722,777 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Texas Health Hospital Frisco
- Location: Frisco, Texas
- EIN (IRS): 83-1954982
- CCN (CMS): 670260
- Ranked index position: #269 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,807,846
- IRS 990 Sch. H line 7a (c) gross: $3,964,008
- IRS 990 Sch. H line 7a (d) offset: $156,162
- IRS 990 Sch. H line 7b Medicaid (net): $2,950,839
- IRS 990 total community benefit: $8,278,207 (6.0% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,183,066
- CMS S-10 line 23 col 1 (uninsured): $4,460,289
- CMS S-10 line 23 col 2 (insured): $722,777
- CMS S-10 line 30 (uncompensated care): $6,978,101
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,375,220 (27% of larger)
- Total expenses (IRS 990): $138,521,606
- Total operating expenses (CMS G-3): $138,541,903
- Home-county CDC SVI (2022): 38th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/831954982/202303129349301235/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=670260)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=831954982)

## Other ranked hospitals in Texas

- [Hendrick Medical Center](https://troveproject.com/hospitals/hendrick-medical-center/index.md) (Abilene): IRS $4.5M, CMS $24.5M
- [Ascension Providence](https://troveproject.com/hospitals/ascension-providence/index.md) (Waco): IRS $7.3M, CMS $24.5M
- [Cook Childrens Medical Center](https://troveproject.com/hospitals/cook-childrens-medical-center/index.md) (Fort Worth): IRS $11.3M, CMS $26.8M
- [Good Shepherd Medical Center](https://troveproject.com/hospitals/good-shepherd-medical-center-tx/index.md) (Longview): IRS $40.4M, CMS $51.7M
- [Peterson Regional Medical Center](https://troveproject.com/hospitals/peterson-regional-medical-center/index.md) (Kerrville): IRS $5.9M, CMS $15.3M
- [Chi St Lukes Health Baylor Med Ctr](https://troveproject.com/hospitals/chi-st-lukes-health-baylor-med-ctr/index.md) (Houston): IRS $23.7M, CMS $32.2M
- [Mission Regional Medical Center](https://troveproject.com/hospitals/mission-regional-medical-center/index.md) (Mission): IRS $21.5M, CMS $13.7M
- [Huntsville Memorial](https://troveproject.com/hospitals/huntsville-memorial/index.md) (Huntsville): IRS $13.8M, CMS $6.7M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '831954982';
```

Page: https://troveproject.com/hospitals/texas-health-hospital-frisco/ (updated 2026-12-10). All Texas hospitals: https://troveproject.com/hospitals/texas/. Not medical, legal, or financial advice.
