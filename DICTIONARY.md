# cms-aco-performance data dictionary

Source: [CMS Medicare Shared Savings Program public use files](https://data.cms.gov/medicare-shared-savings-program/performance-year-financial-and-quality-results)
Methodology: https://data.cms.gov/resources/performance-year-financial-and-quality-results-methodology
All source columns are exact VARCHAR copies (blanks '' preserve CMS suppression markers; '-' markers are source values). Family views (`results`, `organizations`, `participants`, `county_assigned`) normalize column NAMES only and add `source_table`; values are never changed.

## county_assigned_2016

Number of MSSP ACO assigned beneficiaries by county, 2016-01-15 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 98,208

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2016 |  |
| ACO ID | VARCHAR | 0.0% | A00755 |  |
| State Name | VARCHAR | 0.0% | Alabama |  |
| County Name | VARCHAR | 0.0% | Abbeville |  |
| State ID | VARCHAR | 0.0% | 1 |  |
| County ID | VARCHAR | 0.0% | 0 |  |
| ESRD assigned beneficiary person-years | VARCHAR | 0.0% |  |  |
| DISABLED assigned beneficiary person-years | VARCHAR | 0.0% |  |  |
| AGED/DUAL assigned beneficiary person-years | VARCHAR | 0.0% |  |  |
| AGED/NON-DUAL assigned beneficiary person-years | VARCHAR | 0.0% |  |  |
| Total assigned beneficiary person-years | VARCHAR | 0.0% |  |  |
| Total assigned beneficiaries | VARCHAR | 0.0% |  |  |
| source_vintage | VARCHAR | 0.0% | 2016-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | ff0d442b-8c0d-44ba-b8cd-6e392e30fab0 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2017

Number of MSSP ACO assigned beneficiaries by county, 2017-01-15 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 109,900

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2017 |  |
| ACO ID | VARCHAR | 0.0% | A00755 |  |
| State Name | VARCHAR | 0.0% | Alabama |  |
| County Name | VARCHAR | 0.0% | Abbeville |  |
| State ID | VARCHAR | 0.0% | 1 |  |
| County ID | VARCHAR | 0.0% | 0 |  |
| ESRD assigned beneficiary person-years	 | VARCHAR | 0.0% | * |  |
| DISABLED assigned beneficiary person-years	 | VARCHAR | 0.0% | * |  |
| AGED/DUAL assigned beneficiary person-years	 | VARCHAR | 0.0% | * |  |
| AGED/NON-DUAL assigned beneficiary person-years	 | VARCHAR | 0.0% | * |  |
| Total assigned beneficiary person-years	 | VARCHAR | 0.0% | * |  |
| Total assigned beneficiaries	 | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2017-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | c2b153f1-8354-4132-b6ac-9817023db82f | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2018

Number of MSSP ACO assigned beneficiaries by county, 2018-01-15 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 131,165

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2018 |  |
| ACO ID | VARCHAR | 0.0% | A1001 |  |
| State name | VARCHAR | 0.0% | Alabama |  |
| County name | VARCHAR | 0.0% | Abbeville |  |
| State ID | VARCHAR | 0.0% | 1 |  |
| County ID | VARCHAR | 0.0% | 0 |  |
| ESRD assigned beneficiary person-years | VARCHAR | 0.0% | * |  |
| DISABLED assigned beneficiary person-years | VARCHAR | 0.0% | * |  |
| AGED/DUAL assigned beneficiary person-years | VARCHAR | 0.0% | * |  |
| AGED/NON-DUAL assigned beneficiary person-years | VARCHAR | 0.0% | * |  |
| Total assigned beneficiary person-years | VARCHAR | 0.0% | * |  |
| Total assigned beneficiaries | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2018-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | ee439bd7-ac96-43aa-99c7-86e5c8ede0bc | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2019

Number of MSSP ACO assigned beneficiaries by county, 2019-01-31 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 122,627

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| state_name | VARCHAR | 0.0% | Alabama |  |
| county_name | VARCHAR | 0.0% | Abbeville |  |
| state_id | VARCHAR | 0.0% | 1 |  |
| county_id | VARCHAR | 0.0% | 0 |  |
| ab_psn_yrs_esrd | VARCHAR | 0.0% | * |  |
| ab_psn_yrs_dis | VARCHAR | 0.0% | * |  |
| ab_psn_yrs_agdu | VARCHAR | 0.0% | * |  |
| ab_psn_yrs_agnd | VARCHAR | 0.0% | * |  |
| tot_ab_psn_yrs | VARCHAR | 0.0% | * |  |
| tot_ab | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2019-01-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | d076f7f0-536a-4944-aa56-8930ced2a06d | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2019_07

Number of MSSP ACO assigned beneficiaries by county, 2019-07-01oc1 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 56,444

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| state_name | VARCHAR | 0.0% | Alabama |  |
| county_name | VARCHAR | 0.0% | Abbeville |  |
| state_id | VARCHAR | 0.0% | 1 |  |
| county_id | VARCHAR | 0.0% | 0 |  |
| ab_psn_yrs_esrd | VARCHAR | 0.0% | * |  |
| ab_psn_yrs_dis | VARCHAR | 0.0% | * |  |
| ab_psn_yrs_agdu | VARCHAR | 0.0% | * |  |
| ab_psn_yrs_agnd | VARCHAR | 0.0% | * |  |
| tot_ab_psn_yrs | VARCHAR | 0.0% | * |  |
| tot_ab | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2019-07-01oc1 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | d73a38fb-2e6e-469f-b369-f685fd45f424 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2020

Number of MSSP ACO assigned beneficiaries by county, 2020-01-01 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 135,418

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2020 |  |
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| State_Name | VARCHAR | 0.0% | Alabama |  |
| County_Name | VARCHAR | 0.0% | Abbeville |  |
| State_ID | VARCHAR | 0.0% | 1 |  |
| County_ID | VARCHAR | 0.0% | 0 |  |
| AB_Psn_Yrs_ESRD | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_DIS | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGDU | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGND | VARCHAR | 0.0% | * |  |
| Tot_AB_Psn_Yrs | VARCHAR | 0.0% | * |  |
| Tot_AB | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2020-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | cff04cbb-6267-47ec-b69d-7a2315b36df3 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2021

Number of MSSP ACO assigned beneficiaries by county, 2021-01-31 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 130,186

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2021 |  |
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| State_Name | VARCHAR | 0.0% | Alabama |  |
| County_Name | VARCHAR | 0.0% | Abbeville |  |
| State_ID | VARCHAR | 0.0% | 01 |  |
| County_ID | VARCHAR | 0.0% | 000 |  |
| AB_Psn_Yrs_ESRD | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_DIS | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGDU | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGND | VARCHAR | 0.0% | * |  |
| Tot_AB_Psn_Yrs | VARCHAR | 0.0% | * |  |
| Tot_AB | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2021-01-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 95490093-9f62-4566-b9bf-693d2a00fe08 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2022

Number of MSSP ACO assigned beneficiaries by county, 2022-02-01 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 136,150

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2022 |  |
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| State_Name | VARCHAR | 0.0% | Alabama |  |
| County_Name | VARCHAR | 0.0% | Abbeville |  |
| State_ID | VARCHAR | 0.0% | 1 |  |
| County_ID | VARCHAR | 0.0% | 0 |  |
| AB_Psn_Yrs_ESRD | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_DIS | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGDU | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGND | VARCHAR | 0.0% | * |  |
| Tot_AB_Psn_Yrs | VARCHAR | 0.0% | * |  |
| Tot_AB | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2022-02-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 7071eb0c-71b6-450d-b3c2-077a3166ed46 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2023

Number of MSSP ACO assigned beneficiaries by county, 2023-01-01 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 129,750

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2023 |  |
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| State_Name | VARCHAR | 0.0% | ALABAMA |  |
| County_Name | VARCHAR | 0.0% | ABBEVILLE |  |
| State_ID | VARCHAR | 0.0% | 01 |  |
| County_ID | VARCHAR | 0.0% | 000 |  |
| AB_Psn_Yrs_ESRD | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_DIS | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGDU | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGND | VARCHAR | 0.0% | * |  |
| Tot_AB_Psn_Yrs | VARCHAR | 0.0% | * |  |
| Tot_AB | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2023-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 4f64f8d2-f62b-4690-8ce4-85a9cf9adb76 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## county_assigned_2024

Number of MSSP ACO assigned beneficiaries by county, 2024-12-01 vintage, exact VARCHAR copy. One row per ACO x state x county; person-year and headcount fields as published (small cells suppressed by CMS).

Rows: 135,203

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Year | VARCHAR | 0.0% | 2024 |  |
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| State_Name | VARCHAR | 0.0% | ALABAMA |  |
| County_Name | VARCHAR | 0.0% | ABBEVILLE |  |
| State_ID | VARCHAR | 0.0% | 1 |  |
| County_ID | VARCHAR | 0.0% | 0 |  |
| AB_Psn_Yrs_ESRD | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_DIS | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGDU | VARCHAR | 0.0% | * |  |
| AB_Psn_Yrs_AGND | VARCHAR | 0.0% | * |  |
| Tot_AB_Psn_Yrs | VARCHAR | 0.0% | * |  |
| Tot_AB | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2024-12-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | ae8c9418-acc9-4442-b217-33291448f6b8 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2014

MSSP Accountable Care Organizations roster, 2014-12-31 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 338

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_name | VARCHAR | 0.0% | A.M. Beajow, M.D. Internal Medicine Associates ACO, P.C |  |
| aco_address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, New Hampshire 03103 |  |
| aco_service_area | VARCHAR | 0.0% | Alabama |  |
| aco_website_address | VARCHAR | 0.0% |  |  |
| aco_executive_name | VARCHAR | 0.0% | Aaron Bloomquist |  |
| aco_executive_email | VARCHAR | 0.0% | ACMGroupFL@aol.com |  |
| aco_executive_phone | VARCHAR | 0.0% | (201) 666-3900 |  |
| aco_public_contact_name | VARCHAR | 0.0% | Aaron Bloomquist |  |
| aco_public_contact_email | VARCHAR | 0.0% | ACO@mercydesmoines.org |  |
| aco_public_contact_phone | VARCHAR | 0.0% | (201) 666-3900 |  |
| source_vintage | VARCHAR | 0.0% | 2014-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 3ad5bcaf-8818-48b1-b94d-ef6faf26e297 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2015

MSSP Accountable Care Organizations roster, 2015-12-31 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 397

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| aco_address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, New Hampshire 03103 |  |
| aco_service_area | VARCHAR | 0.0% | AK, MT, WA |  |
| aco_website_address | VARCHAR | 0.0% |  |  |
| aco_executive_name | VARCHAR | 0.0% | Aaron Shepley |  |
| aco_executive_email | VARCHAR | 0.0% | Abdella@cchn.net |  |
| aco_executive_phone | VARCHAR | 0.0% | (201) 541-6312 |  |
| public_contact_name | VARCHAR | 0.0% | Abby Brookover |  |
| public_contact_email | VARCHAR | 0.0% |  |  |
| public_contact_phone | VARCHAR | 0.0% | (201) 541-6312 |  |
| aco_zip | VARCHAR | 0.0% | 00936-8014 |  |
| lat | VARCHAR | 0.0% | 18.466224 |  |
| long | VARCHAR | 0.0% | -100.777575 |  |
| source_vintage | VARCHAR | 0.0% | 2015-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 3a6aa76e-996a-4440-a4ad-b8c441b185e7 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2016

MSSP Accountable Care Organizations roster, 2016-12-31 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 433

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_num | VARCHAR | 0.0% | A00755 |  |
| aco_name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| aco_service_area | VARCHAR | 0.0% | AK, MT, WA |  |
| aco_agreement_type | VARCHAR | 0.0% | Initial |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2014 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| track_3 | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, New Hampshire, 03103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% | Aaron Crane |  |
| aco_exec_email | VARCHAR | 0.0% | ACO@myempiremedical.net |  |
| aco_exec_phone | VARCHAR | 0.0% | (201) 541-6312 |  |
| aco_public_name | VARCHAR | 0.0% | Abby  McNeil |  |
| aco_public_email | VARCHAR | 0.0% |  |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 415-0682 |  |
| aco_zip | VARCHAR | 0.0% | 01605 |  |
| lat | VARCHAR | 0.0% | 25.7845744 |  |
| long | VARCHAR | 0.0% | -100.777575 |  |
| source_vintage | VARCHAR | 0.0% | 2016-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 50a58526-8cf0-4f91-93ec-3712e73d559c | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2017

MSSP Accountable Care Organizations roster, 2017-01-01 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 480

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_num | VARCHAR | 0.0% | A00755 |  |
| aco_name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| aco_service_area | VARCHAR | 0.0% | AK, CA, WA |  |
| aco_agreement_type | VARCHAR | 0.0% | Initial |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2014 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| track_3 | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH, Lake Success, New York 11042 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% | Aaron Crane |  |
| aco_exec_email | VARCHAR | 0.0% | ARIC.COFFMAN@ABQHP.COM |  |
| aco_exec_phone | VARCHAR | 0.0% | (201) 379-5660 |  |
| aco_public_name | VARCHAR | 0.0% | Abby Brookover |  |
| aco_public_email | VARCHAR | 0.0% | Ana.Marengo@nychhc.org |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 379-5660 |  |
| aco_zip | VARCHAR | 0.0% | 00918 |  |
| lat | VARCHAR | 0.0% | 18.4231863 |  |
| long | VARCHAR | 0.0% | -100.4338598 |  |
| source_vintage | VARCHAR | 0.0% | 2017-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | bd0ce4bd-7306-4a0f-8cea-ba5c9e141cdd | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2018

MSSP Accountable Care Organizations roster, 2018-01-01 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 561

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_num | VARCHAR | 0.0% | A00396 |  |
| aco_name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| aco_service_area | VARCHAR | 0.0% | AK, AZ, NM, NV |  |
| aco_agreement_type | VARCHAR | 0.0% | Currently Participating |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2016 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_1+ | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| track_3 | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH, Lake Success, New York, 11042 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% | Adam Jarrett |  |
| aco_exec_email | VARCHAR | 0.0% |  Jennifer.Sharp-Warthan@tpmgpc.com |  |
| aco_exec_phone | VARCHAR | 0.0% | (201) 426-6526 x705 |  |
| aco_public_name | VARCHAR | 0.0% |  John  Lines |  |
| aco_public_email | VARCHAR | 0.0% |  jplines@lghealth.org |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| aco_zip | VARCHAR | 0.0% | 00918 |  |
| lat | VARCHAR | 0.0% | 18.4231863 |  |
| long | VARCHAR | 0.0% | -101.8912391 |  |
| source_vintage | VARCHAR | 0.0% | 2018-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 3b8bd4de-3e42-4cf2-9a88-b156a261d572 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2019

MSSP Accountable Care Organizations roster, 2019-01-01 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 487

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_num | VARCHAR | 0.0% | A00396 |  |
| aco_name | VARCHAR | 0.0% | ACMG |  |
| aco_service_area | VARCHAR | 0.0% | AL |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 0:00 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2016 0:00 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_1+ | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| track_3 | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH, Lake Success, NY, 11042 |  |
| aco_public_reporting_website | VARCHAR | 0.0% | :http://www.villagemdnhaco.com/villagemd-new-hampshire-aco-llc |  |
| aco_exec_name | VARCHAR | 0.0% | Adrienne Opalka |  |
| aco_exec_email | VARCHAR | 0.0% | Adrienne.Opalka@UniversalAmerican.com |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | Aaron Sadler |  |
| aco_public_email | VARCHAR | 0.0% | ACO@ah.org |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% | Aaron J Lund |  |
| aco_medical_director_name | VARCHAR | 0.0% | Abigail DeVries |  |
| aco_zip | VARCHAR | 0.0% | 00918 |  |
| lat | VARCHAR | 0.0% | 18.4231863 |  |
| long | VARCHAR | 0.0% | -101.8912391 |  |
| source_vintage | VARCHAR | 0.0% | 2019-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 58ce66bf-aeae-499b-a3af-7607e9d6b052 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2019_07

MSSP Accountable Care Organizations roster, 2019-07-31oc1 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 518

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | ACMG |  |
| aco_service_area | VARCHAR | 0.0% | AK, CA, MT, WA |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2017 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_1+ | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH - Suite 320, Lake Success, NY, 11042 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | Abby Brookover |  |
| aco_public_email | VARCHAR | 0.0% | ACO@ah.org |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| aco_zip | VARCHAR | 0.0% | 00918 |  |
| lat | VARCHAR | 0.0% | 18.4231863 |  |
| long | VARCHAR | 0.0% | -101.8912391 |  |
| source_vintage | VARCHAR | 0.0% | 2019-07-31oc1 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 8a5f2a5a-f897-4a78-b38f-c2c74a532e25 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2020

MSSP Accountable Care Organizations roster, 2020-01-07 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 517

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | 360 ACO |  |
| aco_service_area | VARCHAR | 0.0% | AK, CA, WA |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2018 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_1+ | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH - Suite 320, Lake Success, NY, 11042 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | Abby McNeil |  |
| aco_public_email | VARCHAR | 0.0% | ACO@ah.org |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| aco_zip | VARCHAR | 0.0% | 01605 |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.8912391 |  |
| source_vintage | VARCHAR | 0.0% | 2020-01-07 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 37bec819-7143-4b81-b3e0-d2d74b2a9ea1 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2021

MSSP Accountable Care Organizations roster, 2021-01-11 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 477

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | 360 ACO |  |
| aco_service_area | VARCHAR | 0.0% | AK, CA, MT, WA |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2018 |  |
| re-entering_acos | VARCHAR | 0.0% | 0 |  |
| track_1 | VARCHAR | 0.0% | 0 |  |
| track_1+ | VARCHAR | 0.0% | 0 |  |
| track_2 | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% | Adrienne Gerlach |  |
| aco_exec_email | VARCHAR | 0.0% | ACOOPERATIONS1@GMAIL.COM |  |
| aco_exec_phone | VARCHAR | 0.0% | (201) 447-8031 |  |
| aco_public_name | VARCHAR | 0.0% | Abby McNeil |  |
| aco_public_email | VARCHAR | 0.0% | ACO@ah.org |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% | Aaron Williams |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| aco_zip | VARCHAR | 0.0% | 01605 |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.8912391 |  |
| source_vintage | VARCHAR | 0.0% | 2021-01-11 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 0ece71c6-1112-47b3-8f7a-5385087e7041 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2022

MSSP Accountable Care Organizations roster, 2022-01-01 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 483

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | 360 ACO |  |
| aco_service_area | VARCHAR | 0.0% | AK, CA, OR, WA |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2020 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | ABIOLA FAMILUSI |  |
| aco_public_email | VARCHAR | 0.0% | AFAMILUSI@EMPIREACO.COM |  |
| aco_public_phone | VARCHAR | 0.0% | (195) 429-08918 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.8925584 |  |
| source_vintage | VARCHAR | 0.0% | 2022-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | b9d03601-1187-4c25-aca6-5754e88ba0cf | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2023

MSSP Accountable Care Organizations roster, 2023-01-13 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 456

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | ACMG Health Systems, Inc. |  |
| aco_service_area | VARCHAR | 0.0% | AK, AZ, NM |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2020 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | ABIOLA FAMILUSI |  |
| aco_public_email | VARCHAR | 0.0% | AFAMILUSI@EMPIREACO.COM |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 565-2537 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.8925584 |  |
| source_vintage | VARCHAR | 0.0% | 2023-01-13 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | ea96c3ef-0dcb-4549-9866-03f087e81a5d | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2024

MSSP Accountable Care Organizations roster, 2024-01-24 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 480

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | ACME Health Partners ACO |  |
| aco_service_area | VARCHAR | 0.0% | AK |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 01/01/2013 |  |
| current_start_date | VARCHAR | 0.0% | 01/01/2020 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| aip | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% | ACCQualityHealthII.com |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | ABIOLA FAMILUSI |  |
| aco_public_email | VARCHAR | 0.0% | ABARRETT15@PARTNERS.ORG |  |
| aco_public_phone | VARCHAR | 0.0% | (131) 085-0627 x9 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.8925584 |  |
| source_vintage | VARCHAR | 0.0% | 2024-01-24 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 20091eb2-c18b-4f38-8758-c00e300124db | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2025

MSSP Accountable Care Organizations roster, 2025-02-01 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 476

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | ABC Network |  |
| aco_service_area | VARCHAR | 0.0% | AK |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2022 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% |  |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| aip | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, NH, 03103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% | ACCQualityHealthII.com |  |
| aco_exec_name | VARCHAR | 0.0% | AMY BYER |  |
| aco_exec_email | VARCHAR | 0.0% | AKQuaco@eastsidehealthnetwork.com |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% |  |  |
| aco_public_email | VARCHAR | 0.0% |  |  |
| aco_public_phone | VARCHAR | 0.0% |  |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.9006454 |  |
| pc_flex_agreement_status | VARCHAR | 0.0% | 0 |  |
| source_vintage | VARCHAR | 0.0% | 2025-02-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | a9a1e2c7-a5be-46fc-b9ff-ea1c9c861263 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## organizations_2026

MSSP Accountable Care Organizations roster, 2026-01-02 vintage, exact VARCHAR copy. One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique).

Rows: 511

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| aco_name | VARCHAR | 0.0% | ABC Network |  |
| aco_service_area | VARCHAR | 0.0% | AK |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 01/01/2013 |  |
| current_start_date | VARCHAR | 0.0% | 01/01/2022 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| aip | VARCHAR | 0.0% | 0 |  |
| pss | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, NH, 03103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% |  |  |
| aco_public_email | VARCHAR | 0.0% |  |  |
| aco_public_phone | VARCHAR | 0.0% |  |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| lat | VARCHAR | 0.0% | 21.3084698 |  |
| long | VARCHAR | 0.0% | -101.9006454 |  |
| pc_flex_agreement_status | VARCHAR | 0.0% | 0 |  |
| source_vintage | VARCHAR | 0.0% | 2026-01-02 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 69ec2609-5ce5-4ce1-b14c-1f8809fda2c2 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2014

MSSP ACO Participants roster, 2014-12-31 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 13,865

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Participant Legal Business Name | VARCHAR | 0.0% | 1 World Medicine |  |
| ACO Legal or Name/Doing Business As | VARCHAR | 0.0% | A.M. Beajow, M.D. Internal Medicine Associates ACO, P.C |  |
| ACO Address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, New Hampshire 03103 |  |
| ACO Service Area | VARCHAR | 0.0% | Alabama |  |
| ACO Website Address | VARCHAR | 0.0% |  |  |
| ACO Executive Name | VARCHAR | 0.0% | Aaron Bloomquist |  |
| ACO Executive Email | VARCHAR | 0.0% | ACMGroupFL@aol.com |  |
| ACO Executive Phone | VARCHAR | 0.0% | (201) 666-3900 |  |
| ACO Public Contact Name | VARCHAR | 0.0% | Aaron Bloomquist |  |
| ACO Public Contact Email | VARCHAR | 0.0% | ACO@mercydesmoines.org |  |
| ACO Public Contact Phone | VARCHAR | 0.0% | (201) 666-3900 |  |
| source_vintage | VARCHAR | 0.0% | 2014-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 5ebc6246-1861-4d9f-92b4-33c69b315d64 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2015

MSSP ACO Participants roster, 2015-12-31 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 15,392

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Participant Legal Business Name | VARCHAR | 0.0% | 1 World Medicine |  |
| ACO Legal or Name/Doing Business As | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO Address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, New Hampshire 03103 |  |
| ACO Service Area | VARCHAR | 0.0% | AK, MT, WA |  |
| ACO Website Address | VARCHAR | 0.0% |  |  |
| ACO Executive Name | VARCHAR | 0.0% | Aaron Shepley |  |
| ACO Executive Email | VARCHAR | 0.0% | Abdella@cchn.net |  |
| ACO Executive Phone | VARCHAR | 0.0% | (201) 541-6312 |  |
| Public Contact Name | VARCHAR | 0.0% | Abby Brookover |  |
| Public Contact Email | VARCHAR | 0.0% |  |  |
| Public Contact Phone | VARCHAR | 0.0% | (201) 541-6312 |  |
| source_vintage | VARCHAR | 0.0% | 2015-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 4a743510-fbc3-4363-aab5-9d6c0fe3dea7 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2016

MSSP ACO Participants roster, 2016-12-31 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 14,817

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| Par_LBN | VARCHAR | 0.0% | 1 Community Wellness & Health Inc |  |
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK, MT, WA |  |
| ACO_Agreement_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2014 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| Track_3 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, New Hampshire, 03103 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% | Aaron Crane |  |
| ACO_Exec_Email | VARCHAR | 0.0% | ACO@myempiremedical.net |  |
| ACO_Exec_Phone | VARCHAR | 0.0% | (201) 541-6312 |  |
| ACO_Public_Name | VARCHAR | 0.0% | Abby  McNeil |  |
| ACO_Public_Email | VARCHAR | 0.0% |  |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 415-0682 |  |
| Zip Code | VARCHAR | 0.0% | 01605(42.289046, -71.79135) |  |
| source_vintage | VARCHAR | 0.0% | 2016-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | d2b525f5-77b6-416e-858c-36c9c381eb33 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2017

MSSP ACO Participants roster, 2017-01-01 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 18,281

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| Par_LBN | VARCHAR | 0.0% | 1211 WPR Medical Services, P.C. |  |
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK, CA, WA |  |
| ACO_Agreement_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2014 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| Track_3 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH, Lake Success, New York 11042 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% | Aaron Crane |  |
| ACO_Exec_Email | VARCHAR | 0.0% | ARIC.COFFMAN@ABQHP.COM |  |
| ACO_Exec_Phone | VARCHAR | 0.0% | (201) 379-5660 |  |
| ACO_Public_Name | VARCHAR | 0.0% | Abby Brookover |  |
| ACO_Public_Email | VARCHAR | 0.0% |  |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 379-5660 |  |
| source_vintage | VARCHAR | 0.0% | 2017-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | bbde17e0-01b1-46d2-b8bf-9949da11a448 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2018

MSSP ACO Participants roster, 2018-01-01 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 20,808

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00396 |  |
| Par_LBN | VARCHAR | 0.0% | (FreedomFamilyMedicalServicesLLC |  |
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK, AZ, NM, NV |  |
| ACO_Agreement_Type | VARCHAR | 0.0% | Currently Participating |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2016 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_1+ | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| Track_3 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH, Lake Success, New York, 11042 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% | Adam Jarrett |  |
| ACO_Exec_Email | VARCHAR | 0.0% |  Jennifer.Sharp-Warthan@tpmgpc.com |  |
| ACO_Exec_Phone | VARCHAR | 0.0% | (201) 426-6526 x705 |  |
| ACO_Public_Name | VARCHAR | 0.0% |  John  Lines |  |
| ACO_Public_Email | VARCHAR | 0.0% |  jplines@lghealth.org |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| source_vintage | VARCHAR | 0.0% | 2018-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 6ed410fb-5e7d-477f-90ed-a499e951c5d1 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2019

MSSP ACO Participants roster, 2019-01-01 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 18,399

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00396 |  |
| Par_LBN | VARCHAR | 0.0% | 1211 WPR Medical Services, P.C. |  |
| ACO_Name | VARCHAR | 0.0% | ACMG |  |
| ACO_Service_Area | VARCHAR | 0.0% | AL |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2016 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_1+ | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| Track_3 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH, Lake Success, NY, 11042 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% | :http://www.villagemdnhaco.com/villagemd-new-hampshire-aco-llc |  |
| ACO_Exec_Name | VARCHAR | 0.0% | Adrienne Opalka |  |
| ACO_Exec_Email | VARCHAR | 0.0% | Adrienne.Opalka@UniversalAmerican.com |  |
| ACO_Exec_Phone | VARCHAR | 0.0% |  |  |
| ACO_Public_Name | VARCHAR | 0.0% | Aaron Sadler |  |
| ACO_Public_Email | VARCHAR | 0.0% | ACO@ah.org |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| ACO_Compliance_Contact_Name | VARCHAR | 0.0% | Aaron J Lund |  |
| ACO_Medical_Director_Name | VARCHAR | 0.0% | Abigail DeVries |  |
| source_vintage | VARCHAR | 0.0% | 2019-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 017e6ab7-7e19-4e98-b4fa-30578b47e578 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2019_07

MSSP ACO Participants roster, 2019-07-31oc1 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 18,305

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| Par_LBN | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| ACO_Name | VARCHAR | 0.0% | ACMG |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK, CA, MT, WA |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2017 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_1+ | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| ENHANCED_Track | VARCHAR | 0.0% | 0 |  |
| BASIC_Track | VARCHAR | 0.0% | 0 |  |
| BASIC_Track_Level | VARCHAR | 0.0% | A |  |
| High_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Low_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH - Suite 320, Lake Success, NY, 11042 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% |  |  |
| ACO_Exec_Email | VARCHAR | 0.0% |  |  |
| ACO_Exec_Phone | VARCHAR | 0.0% |  |  |
| ACO_Public_Name | VARCHAR | 0.0% | Abby Brookover |  |
| ACO_Public_Email | VARCHAR | 0.0% | ACO@ah.org |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| ACO_Compliance_Contact_Name | VARCHAR | 0.0% |  |  |
| ACO_Medical_Director_Name | VARCHAR | 0.0% |  |  |
| ACO_ZIP | VARCHAR | 0.0% | '00918' |  |
| source_vintage | VARCHAR | 0.0% | 2019-07-31oc1 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 2c209bdb-ed0c-42e0-b027-8a97024b8035 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2020

MSSP ACO Participants roster, 2020-01-15 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 17,448

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| Par_LBN | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| ACO_Name | VARCHAR | 0.0% | 360 ACO |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK, CA, WA |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2018 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_1+ | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| BASIC_Track | VARCHAR | 0.0% | 0 |  |
| BASIC_Track_Level | VARCHAR | 0.0% | A |  |
| ENHANCED_Track | VARCHAR | 0.0% | 0 |  |
| High_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Low_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| Prospective_Assignment | VARCHAR | 0.0% | 0 |  |
| Retrospective_Assignment | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Dakota Drive, 1 ProHEALTH - Suite 320, Lake Success, NY, 11042 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% |  |  |
| ACO_Exec_Email | VARCHAR | 0.0% |  |  |
| ACO_Exec_Phone | VARCHAR | 0.0% |  |  |
| ACO_Public_Name | VARCHAR | 0.0% | Abby McNeil |  |
| ACO_Public_Email | VARCHAR | 0.0% | ACO@ah.org |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| ACO_Compliance_Contact_Name | VARCHAR | 0.0% |  |  |
| ACO_Medical_Director_Name | VARCHAR | 0.0% |  |  |
| ACO_ZIP | VARCHAR | 0.0% | '01605' |  |
| source_vintage | VARCHAR | 0.0% | 2020-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 3870b29c-4312-4fb1-a956-71c148ae5b50 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2021

MSSP ACO Participants roster, 2021-01-11 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 16,352

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| Par_LBN | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| ACO_Name | VARCHAR | 0.0% | 360 ACO |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK, CA, MT, WA |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 1/1/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2018 |  |
| Re-entering_ACOs | VARCHAR | 0.0% | 0 |  |
| Track_1 | VARCHAR | 0.0% | 0 |  |
| Track_1+ | VARCHAR | 0.0% | 0 |  |
| Track_2 | VARCHAR | 0.0% | 0 |  |
| BASIC_Track | VARCHAR | 0.0% | 0 |  |
| BASIC_Track_Level | VARCHAR | 0.0% | A |  |
| ENHANCED_Track | VARCHAR | 0.0% | 0 |  |
| High_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Low_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| Prospective_Assignment | VARCHAR | 0.0% | 0 |  |
| Retrospective_Assignment | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% | Adrienne Gerlach |  |
| ACO_Exec_Email | VARCHAR | 0.0% | ACOOPERATIONS1@GMAIL.COM |  |
| ACO_Exec_Phone | VARCHAR | 0.0% | (201) 447-8031 |  |
| ACO_Public_Name | VARCHAR | 0.0% | Abby McNeil |  |
| ACO_Public_Email | VARCHAR | 0.0% | ACO@ah.org |  |
| ACO_Public_Phone | VARCHAR | 0.0% | (201) 251-3354 |  |
| ACO_Compliance_Contact_Name | VARCHAR | 0.0% | Aaron Williams |  |
| ACO_Medical_Director_Name | VARCHAR | 0.0% |  |  |
| ACO_ZIP | VARCHAR | 0.0% | 10004 |  |
| source_vintage | VARCHAR | 0.0% | 2021-01-11 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 7b409bba-ca00-426e-9493-1dc10e5340cc | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2022

MSSP ACO Participants roster, 2022-01-01 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 16,046

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| par_lbn | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| aco_name | VARCHAR | 0.0% | 360 ACO |  |
| aco_service_area | VARCHAR | 0.0% | AK, CA, OR, WA |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2020 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | ABIOLA FAMILUSI |  |
| aco_public_email | VARCHAR | 0.0% | AFAMILUSI@EMPIREACO.COM |  |
| aco_public_phone | VARCHAR | 0.0% | (195) 429-08918 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| source_vintage | VARCHAR | 0.0% | 2022-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 5b678653-aa36-455b-9144-1d073ef7991b | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2023

MSSP ACO Participants roster, 2023-01-13 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 15,551

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| par_lbn | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| aco_name | VARCHAR | 0.0% | ACMG Health Systems, Inc. |  |
| aco_service_area | VARCHAR | 0.0% | AK, AZ, NM |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2020 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% |  |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | ABIOLA FAMILUSI |  |
| aco_public_email | VARCHAR | 0.0% | AFAMILUSI@EMPIREACO.COM |  |
| aco_public_phone | VARCHAR | 0.0% | (201) 565-2537 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| source_vintage | VARCHAR | 0.0% | 2023-01-13 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | fd907586-71e8-4128-ad95-801ee1f4f6f0 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2024

MSSP ACO Participants roster, 2024-01-24 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 15,540

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| par_lbn | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| aco_name | VARCHAR | 0.0% | ACME Health Partners ACO |  |
| aco_service_area | VARCHAR | 0.0% | AK |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 01/01/2013 |  |
| current_start_date | VARCHAR | 0.0% | 01/01/2020 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% | A |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| aip | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Federal Street, Suite S-400, Camden, NJ, 08103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% | ACCQualityHealthII.com |  |
| aco_exec_name | VARCHAR | 0.0% |  |  |
| aco_exec_email | VARCHAR | 0.0% |  |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% | ABIOLA FAMILUSI |  |
| aco_public_email | VARCHAR | 0.0% | ABARRETT15@PARTNERS.ORG |  |
| aco_public_phone | VARCHAR | 0.0% | (131) 085-0627 x9 |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| source_vintage | VARCHAR | 0.0% | 2024-01-24 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 42b86f46-d8be-4e6d-bd03-b0b32dafe2d5 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2025

MSSP ACO Participants roster, 2025-02-01 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 15,192

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| aco_id | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages |
| par_lbn | VARCHAR | 0.0% | 1211 WPR MEDICAL SERVICES PC |  |
| aco_name | VARCHAR | 0.0% | ABC Network |  |
| aco_service_area | VARCHAR | 0.0% | AK |  |
| agreement_period_num | VARCHAR | 0.0% | 1 |  |
| initial_start_date | VARCHAR | 0.0% | 1/1/2013 |  |
| current_start_date | VARCHAR | 0.0% | 1/1/2022 |  |
| re-entering_aco | VARCHAR | 0.0% | 0 |  |
| basic_track | VARCHAR | 0.0% | 0 |  |
| basic_track_level | VARCHAR | 0.0% |  |  |
| enhanced_track | VARCHAR | 0.0% | 0 |  |
| high_revenue_aco | VARCHAR | 0.0% | 0 |  |
| low_revenue_aco | VARCHAR | 0.0% | 0 |  |
| adv_pay | VARCHAR | 0.0% | 0 |  |
| aim | VARCHAR | 0.0% | 0 |  |
| aip | VARCHAR | 0.0% | 0 |  |
| snf_3-day_rule_waiver | VARCHAR | 0.0% | 0 |  |
| prospective_assignment | VARCHAR | 0.0% | 0 |  |
| retrospective_assignment | VARCHAR | 0.0% | 0 |  |
| aco_address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, NH, 03103 |  |
| aco_public_reporting_website | VARCHAR | 0.0% | ACCQualityHealthII.com |  |
| aco_exec_name | VARCHAR | 0.0% | AMY BYER |  |
| aco_exec_email | VARCHAR | 0.0% | AKQuaco@eastsidehealthnetwork.com |  |
| aco_exec_phone | VARCHAR | 0.0% |  |  |
| aco_public_name | VARCHAR | 0.0% |  |  |
| aco_public_email | VARCHAR | 0.0% |  |  |
| aco_public_phone | VARCHAR | 0.0% |  |  |
| aco_compliance_contact_name | VARCHAR | 0.0% |  |  |
| aco_medical_director_name | VARCHAR | 0.0% |  |  |
| pc_flex_agreement_status | VARCHAR | 0.0% | 0 |  |
| source_vintage | VARCHAR | 0.0% | 2025-02-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 5be87981-41ad-41bc-964e-af5cbf22d5af | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## participants_2026

MSSP ACO Participants roster, 2026-01-01 vintage, exact VARCHAR copy. One row per listed participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) per ACO; repeats exist in the source.

Rows: 15,370

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID  | VARCHAR | 0.0% | A1001 |  |
| Par_LBN | VARCHAR | 0.0% | 100 PERCENT HEALTHCARE LLC |  |
| ACO_Name | VARCHAR | 0.0% | ABC Network |  |
| ACO_Service_Area | VARCHAR | 0.0% | AK |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2022 |  |
| Re-entering_ACO | VARCHAR | 0.0% | 0 |  |
| BASIC_Track | VARCHAR | 0.0% | 0 |  |
| BASIC_Track_Level | VARCHAR | 0.0% | A |  |
| ENHANCED_Track | VARCHAR | 0.0% | 0 |  |
| High_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Low_Revenue_ACO | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| AIP | VARCHAR | 0.0% | 0 |  |
| PSS | VARCHAR | 0.0% | 0 |  |
| SNF_3-Day_Rule_Waiver | VARCHAR | 0.0% | 0 |  |
| Prospective_Assignment | VARCHAR | 0.0% | 0 |  |
| Retrospective_Assignment | VARCHAR | 0.0% | 0 |  |
| ACO_Address | VARCHAR | 0.0% | 1 Elliot Way, Manchester, NH, 03103 |  |
| ACO_Public_Reporting_Website | VARCHAR | 0.0% |  |  |
| ACO_Exec_Name | VARCHAR | 0.0% |  |  |
| ACO_Exec_Email | VARCHAR | 0.0% |  |  |
| ACO_Exec_Phone | VARCHAR | 0.0% |  |  |
| ACO_Public_Name | VARCHAR | 0.0% |  |  |
| ACO_Public_Email | VARCHAR | 0.0% |  |  |
| ACO_Public_Phone | VARCHAR | 0.0% |  |  |
| ACO_Compliance_Contact_Name | VARCHAR | 0.0% |  |  |
| ACO_Medical_Director_Name | VARCHAR | 0.0% |  |  |
| pc_flex_agreement_status | VARCHAR | 0.0% | 0 |  |
| source_vintage | VARCHAR | 0.0% | 2026-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 9767cb68-8ea9-4f0b-8179-9431abc89f11 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2013

MSSP Performance Year Financial and Quality Results PUF, 2013-12-31 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved. First-agreement interim/first performance periods; ACOs that started April or July 2012 have first performance periods beginning in 2012. Not comparable to 12-month performance years.

Rows: 220

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| ACO_NAME | VARCHAR | 0.0% | A.M. Beajow, M.D. Internal Medicine Associates ACO, P.C |  |
| Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Track2 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10205 |  |
| MinSavPerc | VARCHAR | 0.0% | 0.02 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1018225 |  |
| QualScore | VARCHAR | 0.0% | 0 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100274771.4 |  |
| ABtotExp | VARCHAR | 0.0% | 100247479.8 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 0.5 |  |
| FinalShareRate | VARCHAR | 0.0% | 0 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.782 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.78 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.749 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | 0.925 |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.786 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.794 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.775 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | 0.908 |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.882 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.749 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.824 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | 0.917 |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.896 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.785 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.815 |  |
| N_AB_Year | VARCHAR | 0.0% | 10006 |  |
| N_AB_Year_ESRD | VARCHAR | 0.0% | 100 |  |
| N_AB_Year_DIS | VARCHAR | 0.0% | 1009 |  |
| N_AB_Year_AGED_Dual | VARCHAR | 0.0% | 1015 |  |
| N_AB_Year_AGED_NonDual | VARCHAR | 0.0% | 10055 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1001 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10190 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 1000 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1000 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10023 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10351 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10027 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1260 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1132 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| ADM | VARCHAR | 0.0% | 200 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 176 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| readm_Rate_1000 | VARCHAR | 0.0% | 108 |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 603 |  |
| P_SNF_ADM | VARCHAR | 0.0% | 100 |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1007 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 132 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1016 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 121 |  |
| P_EM_Total | VARCHAR | 0.0% | 10001 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1536 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 2253 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 0 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 0 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Int_Pmt | VARCHAR | 0.0% |  |  |
| MinLossPerc | VARCHAR | 0.0% |  |  |
| EarnShrSavings | VARCHAR | 0.0% | 0 |  |
| OweLosses | VARCHAR | 0.0% |  |  |
| Per_Capita_Exp_ALL_ESRD | VARCHAR | 0.0% | 101510 |  |
| Per_Capita_Exp_ALL_DIS | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_AGDU | VARCHAR | 0.0% | 10005 |  |
| Per_Capita_Exp_ALL_AGND | VARCHAR | 0.0% | 10021 |  |
| CapAnn_HSP | VARCHAR | 0.0% | 101 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1010 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1184 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 101 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1016 |  |
| CapAnn_DME | VARCHAR | 0.0% | 142 |  |
| chf_adm | VARCHAR | 0.0% | * |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| pneu_adm | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2013-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | bc90f498-76f4-4e75-8225-8aae30336059 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2014

MSSP Performance Year Financial and Quality Results PUF, 2014-12-31 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 333

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| ACO_State | VARCHAR | 0.0% | Alabama |  |
| Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Track1 | VARCHAR | 0.0% | 0 |  |
| Track2 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10001 |  |
| Sav_rate | VARCHAR | 0.0% | -0.05 |  |
| MinSavPerc | VARCHAR | 0.0% | 2 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -10093326 |  |
| GenSaveLoss | VARCHAR | 0.0% | 0 |  |
| EarnSaveLoss | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 0 |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10023 |  |
| HistBnchmk | VARCHAR | 0.0% | 10008 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100519504 |  |
| ABtotExp | VARCHAR | 0.0% | 101126474 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 0.5 |  |
| FinalShareRate | VARCHAR | 0.0% | 0 |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10051 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10010 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10045 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10032 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | 100210 |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10019 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10030 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | 100248 |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10007 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10096 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10022 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.792 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.759 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.755 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.789 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.781 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.777 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | 0.895 |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.882 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.75 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.822 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | 0.877 |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.857 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.72 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.832 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | 100 |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1001 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 100 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10020 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1001 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10124 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10354 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1000 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10275 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10109 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10023 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1190 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1087 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| ADM | VARCHAR | 0.0% | 200 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 182 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| readm_Rate_1000 | VARCHAR | 0.0% | 112 |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 391 |  |
| P_SNF_ADM | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1029 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 107 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1018 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 131 |  |
| P_EM_Total | VARCHAR | 0.0% | 10013 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1128 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 2279 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | 1001 |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | 10 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 0 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 0 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| ACO_NAME | VARCHAR | 0.0% | A.M. Beajow, M.D. Internal Medicine Associates ACO, P.C |  |
| N_AB_Year | VARCHAR | 0.0% | 10246 |  |
| N_AB_Year_ESRD | VARCHAR | 0.0% | 1004 |  |
| N_AB_Year_DIS | VARCHAR | 0.0% | 1001 |  |
| N_AB_Year_AGED_Dual | VARCHAR | 0.0% | 101 |  |
| N_AB_Year_AGED_NonDual | VARCHAR | 0.0% | 10044 |  |
| capann_hsp | VARCHAR | 0.0% | 101 |  |
| capann_snf | VARCHAR | 0.0% | * |  |
| capann_opd | VARCHAR | 0.0% | 1000 |  |
| capann_pb | VARCHAR | 0.0% | 1253 |  |
| CapAnn_ambpay | VARCHAR | 0.0% | 100 |  |
| capann_hha | VARCHAR | 0.0% | 1004 |  |
| capann_dme | VARCHAR | 0.0% | 116 |  |
| CHF_ADM | VARCHAR | 0.0% | 10.03997397 |  |
| COPD_ADM | VARCHAR | 0.0% | * |  |
| PNEU_ADM | VARCHAR | 0.0% | * |  |
| source_vintage | VARCHAR | 0.0% | 2014-12-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 0ef9b1e2-e23b-4a01-921c-1ac7290c814b | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2015

MSSP Performance Year Financial and Quality Results PUF, 2015-01-15 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 392

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_State | VARCHAR | 0.0% | Alabama |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10104 |  |
| Sav_rate | VARCHAR | 0.0% | -0.03 |  |
| MinSavPerc | VARCHAR | 0.0% | 12.11 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1004747 |  |
| GenSaveLoss | VARCHAR | 0.0% | 0 |  |
| EarnSaveLoss | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10000 |  |
| HistBnchmk | VARCHAR | 0.0% | 10002 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100014806 |  |
| ABtotExp | VARCHAR | 0.0% | 100512608 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 50 |  |
| FinalShareRate | VARCHAR | 0.0% | 0 |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10023 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10004 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10028 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10037 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10004 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | 100270 |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10026 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10025 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10008 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10032 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10001 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.814 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.762 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.783 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.815 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.763 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.85 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | 0.919 |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.873 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.708 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.839 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.854 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.845 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | 101 |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1000 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1008 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10103 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10004 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | 10061 |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 10225 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1008 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10111 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10058 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1003 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10075 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10066 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10025 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1255 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1160 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 100 |  |
| CapAnn_SNF | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1022 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1298 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1001 |  |
| CapAnn_DME | VARCHAR | 0.0% | 116 |  |
| ADM | VARCHAR | 0.0% | 191 |  |
| ADM_S_Trm | VARCHAR | 0.0% | * |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| chf_adm | VARCHAR | 0.0% | * |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| pneu_adm | VARCHAR | 0.0% | * |  |
| readm_Rate_1000 | VARCHAR | 0.0% | 101 |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 384 |  |
| P_SNF_ADM | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1001 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 111 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1008 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 125 |  |
| P_EM_Total | VARCHAR | 0.0% | 10011 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1056 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 2255 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 101 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 0 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Track1 | VARCHAR | 0.0% | 0 |  |
| Track2 | VARCHAR | 0.0% | 0 |  |
| source_vintage | VARCHAR | 0.0% | 2015-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 156c00e2-ab42-4923-b54f-09c031f5f28d | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2016

MSSP Performance Year Financial and Quality Results PUF, 2016-01-15 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 432

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_State | VARCHAR | 0.0% | Alabama |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Initial_Track_1 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_2 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2014 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10042 |  |
| Sav_rate | VARCHAR | 0.0% | -0.000555556 |  |
| MinSavPerc | VARCHAR | 0.0% | 0 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -10085943 |  |
| GenSaveLoss | VARCHAR | 0.0% | -3319801 |  |
| EarnSaveLoss | VARCHAR | 0.0% | -1327920 |  |
| Met_QPS | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 0.1736 |  |
| Prior_Sav_Adj | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10016 |  |
| HistBnchmk | VARCHAR | 0.0% | 10006 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100623490 |  |
| ABtotExp | VARCHAR | 0.0% | 1000470675 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 0.5 |  |
| FinalShareRate | VARCHAR | 0.0% | 0 |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10043 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10031 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10036 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10005 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10022 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10005 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | 100366 |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10004 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10037 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10019 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10003 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.859 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.724 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.776 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.84 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.757 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.846 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.81 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.746 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.847 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | 0.893 |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.776 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.693 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.853 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 10008 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1004 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10016 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10100 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | 100 |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | 1007 |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | 1002 |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 10010 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1003 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10004 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 1014 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1003 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10043 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10174 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10007 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1849 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1577 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 101 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1003 |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1042 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1448 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1012 |  |
| CapAnn_DME | VARCHAR | 0.0% | 112 |  |
| ADM | VARCHAR | 0.0% | 179 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 171 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| chf_adm | VARCHAR | 0.0% | * |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| readm_Rate_1000 | VARCHAR | 0.0% | 102 |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 398 |  |
| P_SNF_ADM | VARCHAR | 0.0% | 10 |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1004 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 103 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1009 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 119 |  |
| P_EM_Total | VARCHAR | 0.0% | 10012 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1441 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 2289 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 0 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| ACO1 | VARCHAR | 0.0% |  |  |
| ACO2 | VARCHAR | 0.0% |  |  |
| ACO3 | VARCHAR | 0.0% |  |  |
| ACO4 | VARCHAR | 0.0% |  |  |
| ACO5 | VARCHAR | 0.0% |  |  |
| ACO6 | VARCHAR | 0.0% |  |  |
| ACO7 | VARCHAR | 0.0% |  |  |
| ACO34 | VARCHAR | 0.0% |  |  |
| ACO8 | VARCHAR | 0.0% | 12.58 |  |
| ACO35 | VARCHAR | 0.0% | 14.19 |  |
| ACO36 | VARCHAR | 0.0% | 159.68 |  |
| ACO37 | VARCHAR | 0.0% | 100.66 |  |
| ACO38 | VARCHAR | 0.0% | 100.23 |  |
| ACO11 | VARCHAR | 0.0% | 100 |  |
| ACO13 | VARCHAR | 0.0% |  |  |
| ACO14 | VARCHAR | 0.0% |  |  |
| ACO15 | VARCHAR | 0.0% |  |  |
| ACO16 | VARCHAR | 0.0% |  |  |
| ACO17 | VARCHAR | 0.0% |  |  |
| ACO18 | VARCHAR | 0.0% |  |  |
| ACO19 | VARCHAR | 0.0% |  |  |
| ACO20 | VARCHAR | 0.0% |  |  |
| ACO42 | VARCHAR | 0.0% |  |  |
| ACO40 | VARCHAR | 0.0% | - |  |
| DM_Comp | VARCHAR | 0.0% |  |  |
| ACO27 | VARCHAR | 0.0% |  |  |
| ACO41 | VARCHAR | 0.0% |  |  |
| ACO28 | VARCHAR | 0.0% |  |  |
| ACO30 | VARCHAR | 0.0% |  |  |
| pneu_adm | VARCHAR | 0.0% | * |  |
| ACO9 | VARCHAR | 0.0% | 10.02 |  |
| ACO10 | VARCHAR | 0.0% | 10.02 |  |
| ACO39 | VARCHAR | 0.0% |  |  |
| ACO21 | VARCHAR | 0.0% |  |  |
| ACO31 | VARCHAR | 0.0% |  |  |
| ACO33 | VARCHAR | 0.0% |  |  |
| source_vintage | VARCHAR | 0.0% | 2016-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | a290fdd3-976a-4fc9-9139-a98193b3af82 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2017

MSSP Performance Year Financial and Quality Results PUF, 2017-01-15 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 472

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_State | VARCHAR | 0.0% | Alabama |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 0:00 |  |
| Initial_Track_1 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_2 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2014 0:00 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10008 |  |
| Sav_rate | VARCHAR | 0.0% | -0.0000925 |  |
| MinSavPerc | VARCHAR | 0.0% | 0 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -101107 |  |
| GenSaveLoss | VARCHAR | 0.0% | -1075852 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| EarnSaveLoss | VARCHAR | 0.0% | -1467363 |  |
| Met_QPS | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 0.3168 |  |
| Prior_Sav_Adj | VARCHAR | 0.0% |  |  |
| RegTrndUpdt | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10006 |  |
| HistBnchmk | VARCHAR | 0.0% | 10011 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100140019 |  |
| ABtotExp | VARCHAR | 0.0% | 100157742 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 0.5 |  |
| FinalShareRate | VARCHAR | 0.0% | 0 |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10007 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10010 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10124 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10011 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10320 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10028 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% |  |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10021 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10013 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10010 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.706 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.81 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.707 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.711 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.808 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.727 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.676 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.807 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% |  |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.655 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.808 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1001 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1023 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10004 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10004 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 10047 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 10029 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10013 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10485 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1002 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10047 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10111 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% |  |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% |  |  |
| N_Ben_Race_Native | VARCHAR | 0.0% |  |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 11797 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 10295 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 100 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1001 |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1071 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1429 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1000 |  |
| CapAnn_DME | VARCHAR | 0.0% | 127 |  |
| ADM | VARCHAR | 0.0% | 171 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 167 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| chf_adm | VARCHAR | 0.0% | * |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 587 |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1004 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 101 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1010 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 126 |  |
| P_EM_Total | VARCHAR | 0.0% | 10000 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 10050 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 10202 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 100 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 0 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| ACO1 | VARCHAR | 0.0% | 60.98 |  |
| ACO2 | VARCHAR | 0.0% | 71.85 |  |
| ACO3 | VARCHAR | 0.0% | 74.3 |  |
| ACO4 | VARCHAR | 0.0% | 72.17 |  |
| ACO5 | VARCHAR | 0.0% | 48.25 |  |
| ACO6 | VARCHAR | 0.0% | 67.56 |  |
| ACO7 | VARCHAR | 0.0% | 44.47 |  |
| ACO34 | VARCHAR | 0.0% | 13.46 |  |
| ACO8 | VARCHAR | 0.0% | 13.59 |  |
| ACO35 | VARCHAR | 0.0% | 15.32 |  |
| ACO36 | VARCHAR | 0.0% | 38.21 |  |
| ACO37 | VARCHAR | 0.0% | 100.1 |  |
| ACO38 | VARCHAR | 0.0% | 38.14 |  |
| ACO44 | VARCHAR | 0.0% | 100 |  |
| ACO43 | VARCHAR | 0.0% | 1.08 |  |
| ACO11 | VARCHAR | 0.0% | 0 |  |
| ACO12 | VARCHAR | 0.0% |  |  |
| ACO13 | VARCHAR | 0.0% |  |  |
| ACO14 | VARCHAR | 0.0% |  |  |
| ACO15 | VARCHAR | 0.0% |  |  |
| ACO16 | VARCHAR | 0.0% |  |  |
| ACO17 | VARCHAR | 0.0% |  |  |
| ACO18 | VARCHAR | 0.0% | - |  |
| ACO19 | VARCHAR | 0.0% | - |  |
| ACO20 | VARCHAR | 0.0% | - |  |
| ACO42 | VARCHAR | 0.0% | - |  |
| ACO40 | VARCHAR | 0.0% | - |  |
| DM_Comp | VARCHAR | 0.0% | - |  |
| ACO27 | VARCHAR | 0.0% | - |  |
| ACO41 | VARCHAR | 0.0% | - |  |
| ACO28 | VARCHAR | 0.0% | - |  |
| ACO30 | VARCHAR | 0.0% | - |  |
| ACO_Num | VARCHAR | 0.0% | A00755 |  |
| acute_adm | VARCHAR | 0.0% | * |  |
| readm_Rate_1000 | VARCHAR | 0.0% | 105 |  |
| source_vintage | VARCHAR | 0.0% | 2017-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 3b306450-1836-417b-b779-7d70fd2fc734 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2018

MSSP Performance Year Financial and Quality Results PUF, 2018-01-15 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 548

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| chf_adm | VARCHAR | 0.0% | 10 |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | AAMC Collaborative Care Network, LLC |  |
| ACO_State | VARCHAR | 0.0% | AL |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 0:00 |  |
| Initial_Track_1 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_2 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_3 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2015 0:00 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10027 |  |
| Sav_rate | VARCHAR | 0.0% | -0.000367866 |  |
| MinSavPerc | VARCHAR | 0.0% | 0 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1000944 |  |
| GenSaveLoss | VARCHAR | 0.0% | -10895230 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| EarnSaveLoss | VARCHAR | 0.0% | -1003245 |  |
| DisAffQual | VARCHAR | 0.0% | 0 |  |
| Met_QPS | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 0.4545 |  |
| RecvdMean | VARCHAR | 0.0% | 0 |  |
| Prior_Sav_Adj | VARCHAR | 0.0% |  |  |
| RegTrndUpdt | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10003 |  |
| HistBnchmk | VARCHAR | 0.0% | 10005 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100434204 |  |
| ABtotExp | VARCHAR | 0.0% | 100439539 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 0.5 |  |
| FinalShareRate | VARCHAR | 0.0% | 0 |  |
| RevLossLimit | VARCHAR | 0.0% | 0 |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | 100115 |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10165 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | 100701 |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10005 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10107 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10125 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10065 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10011 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | 0.836 |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.715 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.696 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.814 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | 0.811 |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.703 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.682 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.791 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.724 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.622 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.808 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.709 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.634 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.794 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1000 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1001 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 1003 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10055 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | 10014 |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 10021 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 10058 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10009 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10128 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1008 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10049 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10092 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10031 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1577 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1434 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 101 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1004 |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1004 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1502 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1003 |  |
| CapAnn_DME | VARCHAR | 0.0% | 145 |  |
| ADM | VARCHAR | 0.0% | 169 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 163 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 678 |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1003 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 103 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1017 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 105 |  |
| P_EM_Total | VARCHAR | 0.0% | 10002 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 10480 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 1955 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 101 |  |
| SNF_LOS | VARCHAR | 0.0% | 16 |  |
| SNF_PayperStay | VARCHAR | 0.0% | 10006 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 0 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| ACO1 | VARCHAR | 0.0% | 71.89 |  |
| ACO2 | VARCHAR | 0.0% | 75.6 |  |
| ACO3 | VARCHAR | 0.0% | 78.69 |  |
| ACO4 | VARCHAR | 0.0% | 70.27 |  |
| ACO5 | VARCHAR | 0.0% | 45.22 |  |
| ACO6 | VARCHAR | 0.0% | 50.59 |  |
| ACO7 | VARCHAR | 0.0% | 51.94 |  |
| ACO34 | VARCHAR | 0.0% | 13.29 |  |
| ACO8 | VARCHAR | 0.0% | 13.47 |  |
| ACO35 | VARCHAR | 0.0% | 15.12 |  |
| ACO36 | VARCHAR | 0.0% | 21.31 |  |
| ACO37 | VARCHAR | 0.0% | 102 |  |
| ACO38 | VARCHAR | 0.0% | 34.88 |  |
| ACO44 | VARCHAR | 0.0% | 0 |  |
| ACO43 | VARCHAR | 0.0% | 1 |  |
| ACO11 | VARCHAR | 0.0% | 100 |  |
| ACO12 | VARCHAR | 0.0% | - |  |
| ACO13 | VARCHAR | 0.0% | - |  |
| ACO14 | VARCHAR | 0.0% | - |  |
| ACO15 | VARCHAR | 0.0% | - |  |
| ACO16 | VARCHAR | 0.0% | - |  |
| ACO17 | VARCHAR | 0.0% | - |  |
| ACO18 | VARCHAR | 0.0% | - |  |
| ACO19 | VARCHAR | 0.0% | - |  |
| ACO20 | VARCHAR | 0.0% | - |  |
| ACO42 | VARCHAR | 0.0% | - |  |
| ACO40 | VARCHAR | 0.0% | - |  |
| DM_Comp | VARCHAR | 0.0% | - |  |
| ACO27 | VARCHAR | 0.0% | - |  |
| ACO41 | VARCHAR | 0.0% | - |  |
| ACO28 | VARCHAR | 0.0% | - |  |
| ACO30 | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2018-01-15 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 80c86127-8839-4f35-b87b-aa37664afd19 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2019

MSSP Performance Year Financial and Quality Results PUF, 2019-01-31 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved. January-start PY2019 file; 166 of 475 rows are the six-month January-June 2019 performance period (Participation_Six_Months = 1).

Rows: 475

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | ACMG |  |
| ACO_State | VARCHAR | 0.0% | AL |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Participation_Six_Months | VARCHAR | 0.0% | 0 |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Initial_Track_1 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_2 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_3 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_A | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_B | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_C | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_D | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_E | VARCHAR | 0.0% | 0 |  |
| Initial_ENHANCED | VARCHAR | 0.0% | 0 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2016 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_A | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_B | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_C | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_D | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_E | VARCHAR | 0.0% | 0 |  |
| Current_ENHANCED | VARCHAR | 0.0% | 0 |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 100051 |  |
| Sav_rate | VARCHAR | 0.0% | -0.0005 |  |
| MinSavPerc | VARCHAR | 0.0% | 0 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1013138 |  |
| GenSaveLoss | VARCHAR | 0.0% | -10920822 |  |
| DisAdj | VARCHAR | 0.0% | -22,340 |  |
| EarnSaveLoss | VARCHAR | 0.0% | -1278047 |  |
| DisAffQual | VARCHAR | 0.0% | 1 |  |
| Met_QPS | VARCHAR | 0.0% | 1 |  |
| QualScore | VARCHAR | 0.0% | 92.17 |  |
| RecvdMean | VARCHAR | 0.0% | 0 |  |
| Prior_Sav_Adj | VARCHAR | 0.0% |  |  |
| RegTrndUpdt | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10005 |  |
| HistBnchmk | VARCHAR | 0.0% | 10002 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100755173 |  |
| ABtotExp | VARCHAR | 0.0% | 102175386 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 0.5 |  |
| FinalShareRate | VARCHAR | 0.0% | 0.46 |  |
| RevLossLimit | VARCHAR | 0.0% | 0 |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10004 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10031 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10011 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10071 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10019 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10037 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10008 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10025 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10036 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10002 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.721 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.712 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.816 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.722 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.712 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.797 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.73 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.699 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.815 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.686 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.629 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.791 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1002 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1027 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 101257 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10000 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | 1001 |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 10052 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1014 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10063 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 1003 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1000 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10103 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10203 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10080 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 2019 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1763 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 100 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1000 |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | -0.03 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1084 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1768 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1010 |  |
| CapAnn_DME | VARCHAR | 0.0% | 141 |  |
| ADM | VARCHAR | 0.0% | 162 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 148 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| chf_adm | VARCHAR | 0.0% | * |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 689 |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1003 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 102 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1010 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 108 |  |
| P_EM_Total | VARCHAR | 0.0% | 10009 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 10053 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 1875 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 100 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 1 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| ACO1 | VARCHAR | 0.0% | * |  |
| ACO2 | VARCHAR | 0.0% | * |  |
| ACO3 | VARCHAR | 0.0% | * |  |
| ACO4 | VARCHAR | 0.0% | * |  |
| ACO5 | VARCHAR | 0.0% | * |  |
| ACO6 | VARCHAR | 0.0% | * |  |
| ACO7 | VARCHAR | 0.0% | * |  |
| ACO34 | VARCHAR | 0.0% | * |  |
| ACO45 | VARCHAR | 0.0% | * |  |
| ACO46 | VARCHAR | 0.0% | * |  |
| ACO8 | VARCHAR | 0.0% | 12.93 |  |
| ACO38 | VARCHAR | 0.0% | 32.31 |  |
| ACO43 | VARCHAR | 0.0% | 0.81 |  |
| ACO13 | VARCHAR | 0.0% | - |  |
| ACO14 | VARCHAR | 0.0% | - |  |
| ACO17 | VARCHAR | 0.0% | - |  |
| ACO18 | VARCHAR | 0.0% | - |  |
| ACO19 | VARCHAR | 0.0% | - |  |
| ACO20 | VARCHAR | 0.0% | - |  |
| ACO42 | VARCHAR | 0.0% | - |  |
| ACO40 | VARCHAR | 0.0% | - |  |
| ACO27 | VARCHAR | 0.0% | - |  |
| ACO28 | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2019-01-31 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 9c3a4c69-7d00-4307-9b6f-a080dc90417e | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2019_07

MSSP Performance Year Financial and Quality Results PUF, 2019-07-01oc1 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved. July 1 - December 31, 2019 six-month performance period (Pathways to Success July 2019 start cohort; all rows Participation_Six_Months = 1). Overlaps calendar 2019 with the January-start file; never sum the two 2019 files.

Rows: 205

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | ACO Clinical Partners, LLC |  |
| ACO_State | VARCHAR | 0.0% | AL |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Participation_Six_Months | VARCHAR | 0.0% | 1 |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Initial_Track_1 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_2 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_3 | VARCHAR | 0.0% | 0 |  |
| Initial_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_A | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_B | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_C | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_D | VARCHAR | 0.0% | 0 |  |
| Initial_BASIC_E | VARCHAR | 0.0% | 0 |  |
| Initial_ENHANCED | VARCHAR | 0.0% | 0 |  |
| Current_Start_Date | VARCHAR | 0.0% | 07/01/2019 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_A | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_B | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_C | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_D | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_E | VARCHAR | 0.0% | 0 |  |
| Current_ENHANCED | VARCHAR | 0.0% | 0 |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10,095 |  |
| Sav_rate | VARCHAR | 0.0% | -0.03% |  |
| MinSavPerc | VARCHAR | 0.0% | 0.00% |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1,146,415 |  |
| GenSaveLoss | VARCHAR | 0.0% | -1,333,648 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| EarnSaveLoss | VARCHAR | 0.0% | -428,251 |  |
| DisAffQual | VARCHAR | 0.0% | 1 |  |
| Met_QPS | VARCHAR | 0.0% | 1 |  |
| QualScore | VARCHAR | 0.0% | 100 |  |
| RecvdMean | VARCHAR | 0.0% | 0 |  |
| Prior_Sav_Adj | VARCHAR | 0.0% |  |  |
| RegTrndUpdt | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% | 0 |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10,002 |  |
| HistBnchmk | VARCHAR | 0.0% | 10,003 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100,552,203 |  |
| ABtotExp | VARCHAR | 0.0% | 101,119,299 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| QualPerfShare | VARCHAR | 0.0% | 40% |  |
| FinalShareRate | VARCHAR | 0.0% | 37% |  |
| RevLossLimit | VARCHAR | 0.0% | 0 |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | 100,428 |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10,024 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10,128 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10,002 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | 100,299 |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10,005 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10,002 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10,008 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | 100,100 |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10,006 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10,142 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10,022 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | 100,147 |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10,005 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10,934 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10,007 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10,011 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | 0.857 |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.823 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.676 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.84 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | 0.887 |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.826 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.726 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.841 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | 0.896 |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.809 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.709 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.838 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | 0.85 |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.787 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.705 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.816 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | 100 |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1,010 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1,014 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 1,459 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10,041 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | 100 |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | 1,002 |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | 1,009 |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 1,549 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 10018 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10200 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10054 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1004 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10170 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10024 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10074 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 12,535 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1,944 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 1,008 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1,001 |  |
| CapAnn_INP_Other | VARCHAR | 0.0% | 0 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1,128 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1,582 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 1,703 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1,065 |  |
| CapAnn_DME | VARCHAR | 0.0% | 103 |  |
| ADM | VARCHAR | 0.0% | 1,129 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 1,033 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| chf_adm | VARCHAR | 0.0% | 10 |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 699 |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1,041 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 103 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1,233 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 111 |  |
| P_EM_Total | VARCHAR | 0.0% | 10,021 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1,372 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 2,032 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | 1,009 |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | 1,067 |  |
| P_SNF_ADM | VARCHAR | 0.0% | 100 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 10 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 10 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| ACO1 | VARCHAR | 0.0% | * |  |
| ACO2 | VARCHAR | 0.0% | * |  |
| ACO3 | VARCHAR | 0.0% | * |  |
| ACO4 | VARCHAR | 0.0% | * |  |
| ACO5 | VARCHAR | 0.0% | * |  |
| ACO6 | VARCHAR | 0.0% | * |  |
| ACO7 | VARCHAR | 0.0% | * |  |
| ACO34 | VARCHAR | 0.0% | * |  |
| ACO45 | VARCHAR | 0.0% | * |  |
| ACO46 | VARCHAR | 0.0% | * |  |
| ACO8 | VARCHAR | 0.0% | 12.57 |  |
| ACO38 | VARCHAR | 0.0% | 39.15 |  |
| ACO43 | VARCHAR | 0.0% | 0.9 |  |
| ACO13 | VARCHAR | 0.0% | - |  |
| ACO14 | VARCHAR | 0.0% | - |  |
| ACO17 | VARCHAR | 0.0% | - |  |
| ACO18 | VARCHAR | 0.0% | - |  |
| ACO19 | VARCHAR | 0.0% | - |  |
| ACO20 | VARCHAR | 0.0% | - |  |
| ACO42 | VARCHAR | 0.0% | - |  |
| ACO40 | VARCHAR | 0.0% | - |  |
| ACO27 | VARCHAR | 0.0% | - |  |
| ACO28 | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2019-07-01oc1 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 858908f7-37b2-4810-ad34-a6ab66d7a5ef | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2020

MSSP Performance Year Financial and Quality Results PUF, 2020-01-01 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 513

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | 360 ACO |  |
| ACO_State | VARCHAR | 0.0% | AL |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2018 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_A | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_B | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_C | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_D | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_E | VARCHAR | 0.0% | 0 |  |
| Current_ENHANCED | VARCHAR | 0.0% | 0 |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10015 |  |
| MinSavPerc | VARCHAR | 0.0% | 0 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1038848 |  |
| GenSaveLoss | VARCHAR | 0.0% | -7384788 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| EarnSaveLoss | VARCHAR | 0.0% | 0 |  |
| DisAffQual | VARCHAR | 0.0% | 1 |  |
| Met_QPS | VARCHAR | 0.0% | 1 |  |
| QualScore | VARCHAR | 0.0% | 100 |  |
| PosRegAdj | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10001 |  |
| HistBnchmk | VARCHAR | 0.0% | 10003 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100021768 |  |
| ABtotExp | VARCHAR | 0.0% | 100081158 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| FinalShareRate | VARCHAR | 0.0% | 0.39 |  |
| RevLossLimit | VARCHAR | 0.0% | 0 |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10079 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10012 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10009 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10105 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10008 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10007 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10009 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10005 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10009 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.778 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.658 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.822 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.744 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.682 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.798 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.755 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.686 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.822 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.734 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.564 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.788 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1006 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1001 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10015 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10021 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | 1000 |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 100861 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1002 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10006 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10058 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1001 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10014 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10025 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 100571 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1847 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1636 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 101 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1011 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1202 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1385 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1004 |  |
| CapAnn_DME | VARCHAR | 0.0% | 114 |  |
| ADM | VARCHAR | 0.0% | 147 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 141 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1002 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 100 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1145 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 110 |  |
| P_EM_Total | VARCHAR | 0.0% | 10011 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 10120 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 1639 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 100 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 1005 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 1 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Sav_rate | VARCHAR | 0.0% | -0.0003 |  |
| RecvdMean | VARCHAR | 0.0% | 0 |  |
| RegTrndUpdt | VARCHAR | 0.0% | 0 |  |
| QualPerfShare | VARCHAR | 0.0% | 0.4 |  |
| chf_adm | VARCHAR | 0.0% | 10 |  |
| copd_adm | VARCHAR | 0.0% | * |  |
| prov_Rate_1000 | VARCHAR | 0.0% | 637 |  |
| ACO1 | VARCHAR | 0.0% | ^ |  |
| ACO2 | VARCHAR | 0.0% | ^ |  |
| ACO3 | VARCHAR | 0.0% | ^ |  |
| ACO4 | VARCHAR | 0.0% | ^ |  |
| ACO5 | VARCHAR | 0.0% | ^ |  |
| ACO6 | VARCHAR | 0.0% | ^ |  |
| ACO7 | VARCHAR | 0.0% | ^ |  |
| ACO34 | VARCHAR | 0.0% | ^ |  |
| ACO45 | VARCHAR | 0.0% | ^ |  |
| ACO46 | VARCHAR | 0.0% | ^ |  |
| ACO8 | VARCHAR | 0.0% | ~ |  |
| ACO38 | VARCHAR | 0.0% | ~ |  |
| ACO43 | VARCHAR | 0.0% | 0.4 |  |
| ACO13 | VARCHAR | 0.0% | - |  |
| ACO14 | VARCHAR | 0.0% | - |  |
| ACO17 | VARCHAR | 0.0% | - |  |
| ACO18 | VARCHAR | 0.0% | - |  |
| ACO19 | VARCHAR | 0.0% | - |  |
| ACO20 | VARCHAR | 0.0% | - |  |
| ACO42 | VARCHAR | 0.0% | - |  |
| ACO40 | VARCHAR | 0.0% | - |  |
| ACO27 | VARCHAR | 0.0% | - |  |
| ACO28 | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2020-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 8f073013-9db0-4b12-9a34-5802bdabbdfe | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2021

MSSP Performance Year Financial and Quality Results PUF, 2021-01-04 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 475

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | 360 ACO |  |
| ACO_State | VARCHAR | 0.0% | AL |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Initial_Start_Date | VARCHAR | 0.0% | 01/01/2013 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2018 |  |
| Current_Track_1 | VARCHAR | 0.0% | 0 |  |
| Current_Track_2 | VARCHAR | 0.0% | 0 |  |
| Current_Track_3 | VARCHAR | 0.0% | 0 |  |
| Current_Track_1_Plus | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_A | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_B | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_C | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_D | VARCHAR | 0.0% | 0 |  |
| Current_BASIC_E | VARCHAR | 0.0% | 0 |  |
| Current_ENHANCED | VARCHAR | 0.0% | 0 |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Assign_Type | VARCHAR | 0.0% | Prospective |  |
| Adv_Pay | VARCHAR | 0.0% | 0 |  |
| AIM | VARCHAR | 0.0% | 0 |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10,009 |  |
| Sav_Rate | VARCHAR | 0.0% | -0.01% |  |
| MinSavPerc | VARCHAR | 0.0% | 0.00% |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1,039,927 |  |
| GenSaveLoss | VARCHAR | 0.0% | -1,039,927 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| EarnSaveLoss | VARCHAR | 0.0% | 0 |  |
| DisAffQual | VARCHAR | 0.0% | 1 |  |
| Met_QPS | VARCHAR | 0.0% | 1 |  |
| Report_WI | VARCHAR | 0.0% | 0 |  |
| Report_eCQM | VARCHAR | 0.0% | 0 |  |
| Report_CQM | VARCHAR | 0.0% | 0 |  |
| Report_Inc | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 100.00% |  |
| Recvd30p | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% |  |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10,027 |  |
| HistBnchmk | VARCHAR | 0.0% | 10,003 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 1,175,345,650 |  |
| ABtotExp | VARCHAR | 0.0% | 1,091,114,293 |  |
| Adv_Pay_Amt | VARCHAR | 0.0% |  |  |
| Adv_Pay_Recoup | VARCHAR | 0.0% |  |  |
| MaxShareRate | VARCHAR | 0.0% | 40.00% |  |
| FinalShareRate | VARCHAR | 0.0% | 40.00% |  |
| RevLossLimit | VARCHAR | 0.0% | 0 |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10,015 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10,001 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10,000 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10,008 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10,011 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10,007 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10,010 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10,210 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10,001 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10,002 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10,017 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10,001 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10,035 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.789 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.688 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.815 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.751 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.68 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.793 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.767 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.688 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.821 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.761 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.576 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.791 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1,000 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1,003 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 1,062 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10,083 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 1,565 |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1,005 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 1,206 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 1,071 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1,003 |  |
| N_Ben_Female | VARCHAR | 0.0% | 1,685 |  |
| N_Ben_Male | VARCHAR | 0.0% | 1,329 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 1,099 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1,415 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1,348 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 1,293 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1,001 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1,132 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1,502 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1,055 |  |
| CapAnn_DME | VARCHAR | 0.0% | 146 |  |
| ADM | VARCHAR | 0.0% | 115 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 112 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1,015 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 100 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1,013 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 100 |  |
| P_EM_Total | VARCHAR | 0.0% | 10,001 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1,028 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 1,694 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 100 |  |
| SNF_LOS | VARCHAR | 0.0% | 19 |  |
| SNF_PayperStay | VARCHAR | 0.0% | 10,019 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 1,007 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 1,003 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Perc_Dual | VARCHAR | 0.0% | 0.65% |  |
| Perc_CovDiag | VARCHAR | 0.0% | 1.17% |  |
| Perc_CovEpisode | VARCHAR | 0.0% | 0.18% |  |
| Perc_LTI | VARCHAR | 0.0% | * |  |
| CAHPS_1 | VARCHAR | 0.0% | - |  |
| CAHPS_2 | VARCHAR | 0.0% | - |  |
| CAHPS_3 | VARCHAR | 0.0% | - |  |
| CAHPS_4 | VARCHAR | 0.0% | - |  |
| CAHPS_5 | VARCHAR | 0.0% | - |  |
| CAHPS_6 | VARCHAR | 0.0% | - |  |
| CAHPS_7 | VARCHAR | 0.0% | - |  |
| CAHPS_11 | VARCHAR | 0.0% | - |  |
| CAHPS_9 | VARCHAR | 0.0% | - |  |
| CAHPS_8 | VARCHAR | 0.0% | - |  |
| Measure_479 | VARCHAR | 0.0% | - |  |
| Measure_MCC1 | VARCHAR | 0.0% | 17.64 |  |
| QualityID_318 | VARCHAR | 0.0% | - |  |
| QualityID_110 | VARCHAR | 0.0% | - |  |
| QualityID_226 | VARCHAR | 0.0% | - |  |
| QualityID_134_WI | VARCHAR | 0.0% | - |  |
| QualityID_134_eCQM-CQM | VARCHAR | 0.0% | - |  |
| QualityID_113 | VARCHAR | 0.0% | - |  |
| QualityID_112 | VARCHAR | 0.0% | - |  |
| QualityID_438 | VARCHAR | 0.0% | - |  |
| QualityID_370 | VARCHAR | 0.0% | - |  |
| QualityID_001_WI | VARCHAR | 0.0% | - |  |
| QualityID_001_eCQM-CQM | VARCHAR | 0.0% | - |  |
| QualityID_236_WI | VARCHAR | 0.0% | - |  |
| QualityID_236_eCQM-CQM | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2021-01-04 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | bd6b766f-6fa3-43ae-8e9a-319da31dc374 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2022

MSSP Performance Year Financial and Quality Results PUF, 2022-02-01 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 482

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | 360 ACO |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2020 |  |
| Current_Track | VARCHAR | 0.0% | A |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Assign_Type | VARCHAR | 0.0% | Prospective |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 100351 |  |
| Sav_rate | VARCHAR | 0.0% | -0.02% |  |
| MinSavPerc | VARCHAR | 0.0% | 0.00% |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1020616 |  |
| GenSaveLoss | VARCHAR | 0.0% | -1206172 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| Impact_Mid_Year_Termination | VARCHAR | 0.0% | 0 |  |
| EarnSaveLoss | VARCHAR | 0.0% | 0 |  |
| DisAffQual | VARCHAR | 0.0% | 1 |  |
| Met_QPS | VARCHAR | 0.0% | 1 |  |
| Met_30pctl | VARCHAR | 0.0% | 1 |  |
| Met_Incentive | VARCHAR | 0.0% | 0 |  |
| Met_FirstYear | VARCHAR | 0.0% | 0 |  |
| Report_WI | VARCHAR | 0.0% | 0 |  |
| Report_eCQM_CQM | VARCHAR | 0.0% | 0 |  |
| Report_Inc | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 70.63% |  |
| Recvd30p | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% | -1 |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10002 |  |
| HistBnchmk | VARCHAR | 0.0% | 10008 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 101335052 |  |
| ABtotExp | VARCHAR | 0.0% | 100739629 |  |
| FinalShareRate | VARCHAR | 0.0% | 40.00% |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10011 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10044 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10024 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10014 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10064 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10010 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10123 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10003 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10010 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10017 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10010 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.739 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.658 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.792 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.726 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.646 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.771 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.671 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.575 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.761 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.654 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.571 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.764 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1000 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1004 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10004 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10009 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 10011 |  |
| N_Ben_VA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_and_VA | VARCHAR | 0.0% | * |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1007 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10009 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10000 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1002 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10102 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10034 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10006 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Unknown | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 1495 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 1388 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 100 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1005 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1232 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1544 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1001 |  |
| CapAnn_DME | VARCHAR | 0.0% | 147 |  |
| ADM | VARCHAR | 0.0% | 148 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 140 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1033 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 102 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1004 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 106 |  |
| P_EM_Total | VARCHAR | 0.0% | 10016 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1141 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 1747 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 102 |  |
| SNF_LOS | VARCHAR | 0.0% | 17 |  |
| SNF_PayperStay | VARCHAR | 0.0% | 10030 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 10 |  |
| N_PA | VARCHAR | 0.0% | 1 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Perc_Dual | VARCHAR | 0.0% | 0.89% |  |
| Perc_CovDiag | VARCHAR | 0.0% | 10.05% |  |
| Perc_CovEpisode | VARCHAR | 0.0% | 0.73% |  |
| Perc_LTI | VARCHAR | 0.0% | * |  |
| CAHPS_1 | VARCHAR | 0.0% | - |  |
| CAHPS_2 | VARCHAR | 0.0% | - |  |
| CAHPS_3 | VARCHAR | 0.0% | - |  |
| CAHPS_4 | VARCHAR | 0.0% | - |  |
| CAHPS_5 | VARCHAR | 0.0% | - |  |
| CAHPS_6 | VARCHAR | 0.0% | - |  |
| CAHPS_7 | VARCHAR | 0.0% | - |  |
| CAHPS_11 | VARCHAR | 0.0% | - |  |
| CAHPS_9 | VARCHAR | 0.0% | - |  |
| CAHPS_8 | VARCHAR | 0.0% | - |  |
| Measure_479 | VARCHAR | 0.0% | - |  |
| Measure_484 | VARCHAR | 0.0% | - |  |
| QualityID_318 | VARCHAR | 0.0% | - |  |
| QualityID_110 | VARCHAR | 0.0% | - |  |
| QualityID_226 | VARCHAR | 0.0% | - |  |
| QualityID_134_WI | VARCHAR | 0.0% | - |  |
| QualityID_134_eCQM | VARCHAR | 0.0% |  |  |
| QualityID_134_MIPSCQM | VARCHAR | 0.0% |  |  |
| QualityID_113 | VARCHAR | 0.0% | - |  |
| QualityID_112 | VARCHAR | 0.0% | - |  |
| QualityID_438 | VARCHAR | 0.0% | - |  |
| QualityID_370 | VARCHAR | 0.0% | - |  |
| QualityID_001_WI | VARCHAR | 0.0% | - |  |
| QualityID_001_eCQM | VARCHAR | 0.0% |  |  |
| QualityID_001_MIPSCQM | VARCHAR | 0.0% |  |  |
| QualityID_236_WI | VARCHAR | 0.0% | - |  |
| QualityID_236_eCQM | VARCHAR | 0.0% |  |  |
| QualityID_236_MIPSCQM | VARCHAR | 0.0% |  |  |
| source_vintage | VARCHAR | 0.0% | 2022-02-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | a5d74ce2-ba38-47be-8523-146e4ad41832 | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2023

MSSP Performance Year Financial and Quality Results PUF, 2023-10-01 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 453

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | ACMG Health Systems, Inc. |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Current_Start_Date | VARCHAR | 0.0% | 01/01/2020 |  |
| Current_Track | VARCHAR | 0.0% | A |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Assign_Type | VARCHAR | 0.0% | Prospective |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10040 |  |
| Sav_rate | VARCHAR | 0.0% | -0.05% |  |
| MinSavPerc | VARCHAR | 0.0% | 0.00% |  |
| BnchmkMinExp | VARCHAR | 0.0% | -1072733 |  |
| GenSaveLoss | VARCHAR | 0.0% | -1110264 |  |
| DisAdj | VARCHAR | 0.0% |  |  |
| Impact_Mid_Year_Termination | VARCHAR | 0.0% | 0 |  |
| EarnSaveLoss | VARCHAR | 0.0% | -1012204 |  |
| DisAffQual | VARCHAR | 0.0% | 1 |  |
| Met_QPS | VARCHAR | 0.0% | 1 |  |
| Met_AltQPS | VARCHAR | 0.0% | - |  |
| Met_30pctl | VARCHAR | 0.0% | 1 |  |
| Met_Incentive | VARCHAR | 0.0% | 0 |  |
| Met_FirstYear | VARCHAR | 0.0% | 0 |  |
| Report_WI | VARCHAR | 0.0% | 0 |  |
| Report_eCQM_CQM | VARCHAR | 0.0% | 0 |  |
| Report_Inc | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 65.76% |  |
| Recvd30p | VARCHAR | 0.0% | 0 |  |
| PosRegAdj | VARCHAR | 0.0% | -1 |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10030 |  |
| HistBnchmk | VARCHAR | 0.0% | 10030 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 1001102532 |  |
| ABtotExp | VARCHAR | 0.0% | 100155785 |  |
| FinalShareRate | VARCHAR | 0.0% | 40.00% |  |
| FinalLossRate | VARCHAR | 0.0% |  |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10014 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10197 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10008 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10016 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10025 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10079 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10003 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10020 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10006 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10000 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.725 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.674 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.799 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.713 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.622 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.79 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.666 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.574 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.803 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.626 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.531 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.754 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1019 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1004 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10004 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10005 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | 100386 |  |
| N_AB_Year_Dual_PY | VARCHAR | 0.0% | 1021 |  |
| N_AB_Year_NonDual_PY | VARCHAR | 0.0% | 10016 |  |
| N_Ben_VA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_and_VA | VARCHAR | 0.0% | * |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1004 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10007 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 1002 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1002 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10024 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10005 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10003 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Unknown | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 10161 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 11047 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 105 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1032 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1132 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1678 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1008 |  |
| CapAnn_DME | VARCHAR | 0.0% | 175 |  |
| ADM | VARCHAR | 0.0% | 125 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 123 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1025 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 100 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1013 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 100 |  |
| P_EM_Total | VARCHAR | 0.0% | 10003 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 1059 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 1776 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 121 |  |
| SNF_LOS | VARCHAR | 0.0% | 17 |  |
| SNF_PayperStay | VARCHAR | 0.0% | 10015 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 100 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Perc_Dual | VARCHAR | 0.0% | 0.79% |  |
| Perc_CovDiag | VARCHAR | 0.0% | 10.00% |  |
| Perc_CovEpisode | VARCHAR | 0.0% | * |  |
| Perc_LTI | VARCHAR | 0.0% | * |  |
| CAHPS_1 | VARCHAR | 0.0% | - |  |
| CAHPS_2 | VARCHAR | 0.0% | - |  |
| CAHPS_3 | VARCHAR | 0.0% | - |  |
| CAHPS_4 | VARCHAR | 0.0% | - |  |
| CAHPS_5 | VARCHAR | 0.0% | - |  |
| CAHPS_6 | VARCHAR | 0.0% | - |  |
| CAHPS_7 | VARCHAR | 0.0% | - |  |
| CAHPS_11 | VARCHAR | 0.0% | - |  |
| CAHPS_9 | VARCHAR | 0.0% | - |  |
| CAHPS_8 | VARCHAR | 0.0% | - |  |
| Measure_479 | VARCHAR | 0.0% | - |  |
| Measure_484 | VARCHAR | 0.0% | - |  |
| QualityID_318 | VARCHAR | 0.0% | - |  |
| QualityID_110 | VARCHAR | 0.0% | - |  |
| QualityID_226 | VARCHAR | 0.0% | - |  |
| QualityID_134_WI | VARCHAR | 0.0% | - |  |
| QualityID_134_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_134_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_113 | VARCHAR | 0.0% | - |  |
| QualityID_112 | VARCHAR | 0.0% | - |  |
| QualityID_438 | VARCHAR | 0.0% | - |  |
| QualityID_370 | VARCHAR | 0.0% | - |  |
| QualityID_001_WI | VARCHAR | 0.0% | - |  |
| QualityID_001_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_001_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_WI | VARCHAR | 0.0% | - |  |
| QualityID_236_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_MIPSCQM | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2023-10-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 7082a8f1-6d51-4723-853d-086bf254f5fb | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2024

MSSP Performance Year Financial and Quality Results PUF, 2024-01-04 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved.

Rows: 476

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | A2 ACO LLC |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2020 |  |
| Current_Track | VARCHAR | 0.0% | A |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Assign_Type | VARCHAR | 0.0% | Prospective |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10028 |  |
| Sav_rate | VARCHAR | 0.0% | -0.21 |  |
| MinSavPerc | VARCHAR | 0.0% | 0.00 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -10291302 |  |
| GenSaveLoss | VARCHAR | 0.0% | -10291302 |  |
| DisAdj | VARCHAR | 0.0% | - |  |
| Impact_Mid_Year_Termination | VARCHAR | 0.0% | 0 |  |
| EarnSaveLoss | VARCHAR | 0.0% | -111345 |  |
| DisAffQual | VARCHAR | 0.0% | 0 |  |
| Met_QPS | VARCHAR | 0.0% | 0 |  |
| Met_AltQPS | VARCHAR | 0.0% | - |  |
| Met_40pctl | VARCHAR | 0.0% | 0 |  |
| Met_Incentive | VARCHAR | 0.0% | 0 |  |
| Met_FirstYear | VARCHAR | 0.0% | 0 |  |
| Report_WI | VARCHAR | 0.0% | 0 |  |
| Report_eCQM_CQM_MedicareCQM | VARCHAR | 0.0% | 0 |  |
| Met_SSP_quality_reporting_requirements | VARCHAR | 0.0% | 0 |  |
| QualScore | VARCHAR | 0.0% | 34.29 |  |
| Recvd40p | VARCHAR | 0.0% | 0 |  |
| AIP | VARCHAR | 0.0% | 0 |  |
| AIPBalance | VARCHAR | 0.0% | - |  |
| AIPRecoup | VARCHAR | 0.0% | - |  |
| AIPOwe | VARCHAR | 0.0% | - |  |
| RegAdj | VARCHAR | 0.0% | -10 |  |
| PriorSavAdj | VARCHAR | 0.0% | - |  |
| FinalAdjCat | VARCHAR | 0.0% | No Adjustment |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10221 |  |
| Guardrail | VARCHAR | 0.0% | - |  |
| HistBnchmk | VARCHAR | 0.0% | 10009 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100027809 |  |
| ABtotExp | VARCHAR | 0.0% | 100138238 |  |
| FinalShareRate | VARCHAR | 0.0% | 20.00 |  |
| ReducedSS | VARCHAR | 0.0% | 0 |  |
| FinalLossRate | VARCHAR | 0.0% | - |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10025 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10070 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10010 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10018 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10008 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10010 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10058 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10004 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10009 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10752 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10011 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10084 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.775 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.647 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.758 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.755 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.645 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.749 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.725 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.642 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.748 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.709 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.616 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.752 |  |
| Demog_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| Demog_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.876 |  |
| Demog_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.883 |  |
| Demog_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.899 |  |
| Demog_RiskScore_ESRD_BY3 | VARCHAR | 0.0% |  |  |
| Demog_RiskScore_DIS_BY3 | VARCHAR | 0.0% |  |  |
| Demog_RiskScore_AGDU_BY3 | VARCHAR | 0.0% |  |  |
| Demog_RiskScore_AGND_BY3 | VARCHAR | 0.0% |  |  |
| RR_weight_ESRD_PY | VARCHAR | 0.0% | * |  |
| RR_weight_DIS_PY | VARCHAR | 0.0% | 0.005 |  |
| RR_weight_AGDU_PY | VARCHAR | 0.0% | 0.005 |  |
| RR_weight_AGND_PY | VARCHAR | 0.0% | 0.111 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1003 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1000 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10067 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10038 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_Dual_PY | VARCHAR | 0.0% | 10055 |  |
| N_AB_Year_NonDual_PY | VARCHAR | 0.0% | 10021 |  |
| N_Ben_VA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_and_VA | VARCHAR | 0.0% | * |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1002 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10070 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10047 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 10034 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10034 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10043 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10006 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Unknown | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 10620 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 10770 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 100 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1004 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 1284 |  |
| CapAnn_PB | VARCHAR | 0.0% | 1814 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 100 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1002 |  |
| CapAnn_DME | VARCHAR | 0.0% | 1185 |  |
| ADM | VARCHAR | 0.0% | 1197 |  |
| ADM_S_Trm | VARCHAR | 0.0% | * |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1003 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 100 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1014 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 101 |  |
| P_EM_Total | VARCHAR | 0.0% | 10003 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 10730 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 10001 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 12 |  |
| SNF_LOS | VARCHAR | 0.0% | 20 |  |
| SNF_PayperStay | VARCHAR | 0.0% | 10093 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 100 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Perc_Dual | VARCHAR | 0.0% | 0.45 |  |
| Perc_LTI | VARCHAR | 0.0% | * |  |
| CAHPS_1 | VARCHAR | 0.0% | - |  |
| CAHPS_2 | VARCHAR | 0.0% | - |  |
| CAHPS_3 | VARCHAR | 0.0% | - |  |
| CAHPS_4 | VARCHAR | 0.0% | - |  |
| CAHPS_5 | VARCHAR | 0.0% | - |  |
| CAHPS_6 | VARCHAR | 0.0% | - |  |
| CAHPS_7 | VARCHAR | 0.0% | - |  |
| CAHPS_11 | VARCHAR | 0.0% | - |  |
| CAHPS_9 | VARCHAR | 0.0% | - |  |
| CAHPS_8 | VARCHAR | 0.0% | - |  |
| Measure_479 | VARCHAR | 0.0% | - |  |
| Measure_484 | VARCHAR | 0.0% | - |  |
| QualityID_318 | VARCHAR | 0.0% | - |  |
| QualityID_110 | VARCHAR | 0.0% | - |  |
| QualityID_226 | VARCHAR | 0.0% | - |  |
| QualityID_134_WI | VARCHAR | 0.0% | - |  |
| QualityID_134_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_134_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_134_MedicareCQM | VARCHAR | 0.0% | - |  |
| QualityID_113 | VARCHAR | 0.0% | - |  |
| QualityID_112 | VARCHAR | 0.0% | - |  |
| QualityID_438 | VARCHAR | 0.0% | - |  |
| QualityID_370 | VARCHAR | 0.0% | - |  |
| QualityID_001_WI | VARCHAR | 0.0% | - |  |
| QualityID_001_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_001_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_001_MedicareCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_WI | VARCHAR | 0.0% | - |  |
| QualityID_236_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_MedicareCQM | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2024-01-04 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | d33cf946-28cd-4479-b55e-73024331f4ca | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## results_2025

MSSP Performance Year Financial and Quality Results PUF, 2025-01-01 vintage, exact VARCHAR copy. One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; suppression markers and blanks preserved. PY2025 PUF carries ACO PC Flex Model fields; EarnSaveLoss excludes PC Flex settlement adjustments (see EarnSaveLoss_FLEX). Sav_rate is a fraction in this vintage (percent in PY2024).

Rows: 472

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| ACO_ID | VARCHAR | 0.0% | A1001 | MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results) |
| ACO_Name | VARCHAR | 0.0% | A2 ACO LLC |  |
| Agree_Type | VARCHAR | 0.0% | Initial |  |
| Agreement_Period_Num | VARCHAR | 0.0% | 1 |  |
| Current_Start_Date | VARCHAR | 0.0% | 1/1/2022 |  |
| Current_Track | VARCHAR | 0.0% | A |  |
| Risk_Model | VARCHAR | 0.0% | One-Sided |  |
| Assign_Type | VARCHAR | 0.0% | Prospective |  |
| SNF_Waiver | VARCHAR | 0.0% | 0 |  |
| N_AB | VARCHAR | 0.0% | 10037 |  |
| Sav_rate | VARCHAR | 0.0% | -0.0004 |  |
| MinSavPerc | VARCHAR | 0.0% | 0 |  |
| BnchmkMinExp | VARCHAR | 0.0% | -10107569 |  |
| GenSaveLoss | VARCHAR | 0.0% | -10107569 |  |
| DisAdj | VARCHAR | 0.0% | - |  |
| Impact_Mid_Year_Termination | VARCHAR | 0.0% | 0 |  |
| EarnSaveLoss | VARCHAR | 0.0% | -1114014 |  |
| DisAffQual | VARCHAR | 0.0% | 0 |  |
| Met_QPS | VARCHAR | 0.0% | 0 |  |
| Met_AltQPS | VARCHAR | 0.0% | - |  |
| Met_40pctl | VARCHAR | 0.0% | 0 |  |
| Met_Incentive | VARCHAR | 0.0% | 0 |  |
| Met_FirstYear | VARCHAR | 0.0% | 0 |  |
| Report_eCQM | VARCHAR | 0.0% | 0 |  |
| Report_CQM | VARCHAR | 0.0% | 0 |  |
| Report_MedicareCQM | VARCHAR | 0.0% | 0 |  |
| Met_SSP_quality_reporting_requirements | VARCHAR | 0.0% | 1 |  |
| QualScore | VARCHAR | 0.0% | 0.3245 |  |
| Recvd40p | VARCHAR | 0.0% | 0 |  |
| AIP | VARCHAR | 0.0% | 0 |  |
| AIPBalance | VARCHAR | 0.0% | - |  |
| AIPRecoup | VARCHAR | 0.0% | - |  |
| AIPOwe | VARCHAR | 0.0% | - |  |
| RegAdj | VARCHAR | 0.0% | -1 |  |
| PriorSavAdj | VARCHAR | 0.0% | - |  |
| PopulationAdj | VARCHAR | 0.0% | - |  |
| FinalAdjCat | VARCHAR | 0.0% | NoAdjustment |  |
| UpdatedBnchmk | VARCHAR | 0.0% | 10729 |  |
| SL_Guardrail | VARCHAR | 0.0% | - |  |
| MUSPCC_Guardrail_ESRD | VARCHAR | 0.0% | - |  |
| MUSPCC_Guardrail_AGEDIS | VARCHAR | 0.0% | - |  |
| HistBnchmk | VARCHAR | 0.0% | 10007 |  |
| ABtotBnchmk | VARCHAR | 0.0% | 100185933 |  |
| ABtotExp | VARCHAR | 0.0% | 100014719 |  |
| FinalShareRate | VARCHAR | 0.0% | 0.132 |  |
| ReducedSS | VARCHAR | 0.0% | 0 |  |
| FinalLossRate | VARCHAR | 0.0% | - |  |
| Rev_Exp_Cat | VARCHAR | 0.0% | High Revenue |  |
| Per_Capita_Exp_ALL_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY1 | VARCHAR | 0.0% | 10001 |  |
| Per_Capita_Exp_ALL_AGDU_BY1 | VARCHAR | 0.0% | 10023 |  |
| Per_Capita_Exp_ALL_AGND_BY1 | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY2 | VARCHAR | 0.0% | 10030 |  |
| Per_Capita_Exp_ALL_AGDU_BY2 | VARCHAR | 0.0% | 10016 |  |
| Per_Capita_Exp_ALL_AGND_BY2 | VARCHAR | 0.0% | 10000 |  |
| Per_Capita_Exp_ALL_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_BY3 | VARCHAR | 0.0% | 10020 |  |
| Per_Capita_Exp_ALL_AGDU_BY3 | VARCHAR | 0.0% | 10002 |  |
| Per_Capita_Exp_ALL_AGND_BY3 | VARCHAR | 0.0% | 10007 |  |
| Per_Capita_Exp_ALL_ESRD_PY | VARCHAR | 0.0% | * |  |
| Per_Capita_Exp_ALL_DIS_PY | VARCHAR | 0.0% | 10020 |  |
| Per_Capita_Exp_ALL_AGDU_PY | VARCHAR | 0.0% | 10484 |  |
| Per_Capita_Exp_ALL_AGND_PY | VARCHAR | 0.0% | 10016 |  |
| Per_Capita_Exp_TOTAL_PY | VARCHAR | 0.0% | 10027 |  |
| CMS_HCC_RiskScore_ESRD_BY1 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY1 | VARCHAR | 0.0% | 0.748 |  |
| CMS_HCC_RiskScore_AGDU_BY1 | VARCHAR | 0.0% | 0.662 |  |
| CMS_HCC_RiskScore_AGND_BY1 | VARCHAR | 0.0% | 0.783 |  |
| CMS_HCC_RiskScore_ESRD_BY2 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY2 | VARCHAR | 0.0% | 0.715 |  |
| CMS_HCC_RiskScore_AGDU_BY2 | VARCHAR | 0.0% | 0.654 |  |
| CMS_HCC_RiskScore_AGND_BY2 | VARCHAR | 0.0% | 0.762 |  |
| CMS_HCC_RiskScore_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_BY3 | VARCHAR | 0.0% | 0.681 |  |
| CMS_HCC_RiskScore_AGDU_BY3 | VARCHAR | 0.0% | 0.657 |  |
| CMS_HCC_RiskScore_AGND_BY3 | VARCHAR | 0.0% | 0.744 |  |
| CMS_HCC_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| CMS_HCC_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.671 |  |
| CMS_HCC_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.578 |  |
| CMS_HCC_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.744 |  |
| Demog_RiskScore_ESRD_PY | VARCHAR | 0.0% | * |  |
| Demog_RiskScore_DIS_PY | VARCHAR | 0.0% | 0.924 |  |
| Demog_RiskScore_AGDU_PY | VARCHAR | 0.0% | 0.944 |  |
| Demog_RiskScore_AGND_PY | VARCHAR | 0.0% | 0.946 |  |
| Demog_RiskScore_ESRD_BY3 | VARCHAR | 0.0% |  |  |
| Demog_RiskScore_DIS_BY3 | VARCHAR | 0.0% |  |  |
| Demog_RiskScore_AGDU_BY3 | VARCHAR | 0.0% |  |  |
| Demog_RiskScore_AGND_BY3 | VARCHAR | 0.0% |  |  |
| RR_weight_ESRD_PY | VARCHAR | 0.0% | * |  |
| RR_weight_DIS_PY | VARCHAR | 0.0% | 0.005 |  |
| RR_weight_AGDU_PY | VARCHAR | 0.0% | 0.005 |  |
| RR_weight_AGND_PY | VARCHAR | 0.0% | 0.129 |  |
| N_AB_Year_ESRD_BY3 | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_BY3 | VARCHAR | 0.0% | 1005 |  |
| N_AB_Year_AGED_Dual_BY3 | VARCHAR | 0.0% | 1007 |  |
| N_AB_Year_AGED_NonDual_BY3 | VARCHAR | 0.0% | 10029 |  |
| N_AB_Year_PY | VARCHAR | 0.0% | 10111 |  |
| N_AB_Year_ESRD_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_DIS_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_Dual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_AGED_NonDual_PY | VARCHAR | 0.0% | * |  |
| N_AB_Year_Dual_PY | VARCHAR | 0.0% | 1000 |  |
| N_AB_Year_NonDual_PY | VARCHAR | 0.0% | 10006 |  |
| N_Ben_VA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_Only | VARCHAR | 0.0% | * |  |
| N_Ben_CBA_and_VA | VARCHAR | 0.0% | * |  |
| N_Ben_Age_0_64 | VARCHAR | 0.0% | 1000 |  |
| N_Ben_Age_65_74 | VARCHAR | 0.0% | 10159 |  |
| N_Ben_Age_75_84 | VARCHAR | 0.0% | 10114 |  |
| N_Ben_Age_85plus | VARCHAR | 0.0% | 1005 |  |
| N_Ben_Female | VARCHAR | 0.0% | 10033 |  |
| N_Ben_Male | VARCHAR | 0.0% | 10005 |  |
| N_Ben_Race_White | VARCHAR | 0.0% | 10007 |  |
| N_Ben_Race_Black | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Asian | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Hisp | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Native | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Other | VARCHAR | 0.0% | * |  |
| N_Ben_Race_Unknown | VARCHAR | 0.0% | * |  |
| CapAnn_INP_All | VARCHAR | 0.0% | 10091 |  |
| CapAnn_INP_S_trm | VARCHAR | 0.0% | 11148 |  |
| CapAnn_INP_L_trm | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Rehab | VARCHAR | 0.0% | * |  |
| CapAnn_INP_Psych | VARCHAR | 0.0% | * |  |
| CapAnn_HSP | VARCHAR | 0.0% | 102 |  |
| CapAnn_SNF | VARCHAR | 0.0% | 1007 |  |
| CapAnn_OPD | VARCHAR | 0.0% | 10295 |  |
| CapAnn_PB | VARCHAR | 0.0% | 10562 |  |
| CapAnn_AmbPay | VARCHAR | 0.0% | 101 |  |
| CapAnn_HHA | VARCHAR | 0.0% | 1008 |  |
| CapAnn_DME | VARCHAR | 0.0% | 1202 |  |
| ADM | VARCHAR | 0.0% | 1014 |  |
| ADM_S_Trm | VARCHAR | 0.0% | 1124 |  |
| ADM_L_Trm | VARCHAR | 0.0% | * |  |
| ADM_Rehab | VARCHAR | 0.0% | * |  |
| ADM_Psych | VARCHAR | 0.0% | * |  |
| P_EDV_Vis | VARCHAR | 0.0% | 1018 |  |
| P_EDV_Vis_HOSP | VARCHAR | 0.0% | 1023 |  |
| P_CT_VIS | VARCHAR | 0.0% | 1004 |  |
| P_MRI_VIS | VARCHAR | 0.0% | 100 |  |
| P_EM_Total | VARCHAR | 0.0% | 10004 |  |
| P_EM_PCP_Vis | VARCHAR | 0.0% | 10526 |  |
| P_EM_SP_Vis | VARCHAR | 0.0% | 10396 |  |
| P_Nurse_Vis | VARCHAR | 0.0% | * |  |
| P_FQHC_RHC_Vis | VARCHAR | 0.0% | * |  |
| P_SNF_ADM | VARCHAR | 0.0% | 11 |  |
| SNF_LOS | VARCHAR | 0.0% | 20 |  |
| SNF_PayperStay | VARCHAR | 0.0% | 10466 |  |
| N_CAH | VARCHAR | 0.0% | 0 |  |
| N_FQHC | VARCHAR | 0.0% | 0 |  |
| N_RHC | VARCHAR | 0.0% | 0 |  |
| N_ETA | VARCHAR | 0.0% | 0 |  |
| N_Hosp | VARCHAR | 0.0% | 0 |  |
| N_Fac_Other | VARCHAR | 0.0% | 0 |  |
| N_PCP | VARCHAR | 0.0% | 100 |  |
| N_Spec | VARCHAR | 0.0% | 0 |  |
| N_NP | VARCHAR | 0.0% | 10 |  |
| N_PA | VARCHAR | 0.0% | 0 |  |
| N_CNS | VARCHAR | 0.0% | 0 |  |
| Perc_Dual | VARCHAR | 0.0% | 0.0046 |  |
| Perc_LTI | VARCHAR | 0.0% | * |  |
| CAHPS_1 | VARCHAR | 0.0% | - |  |
| CAHPS_2 | VARCHAR | 0.0% | - |  |
| CAHPS_3 | VARCHAR | 0.0% | - |  |
| CAHPS_4 | VARCHAR | 0.0% | - |  |
| CAHPS_5 | VARCHAR | 0.0% | - |  |
| CAHPS_6 | VARCHAR | 0.0% | - |  |
| CAHPS_7 | VARCHAR | 0.0% | - |  |
| CAHPS_11 | VARCHAR | 0.0% | - |  |
| CAHPS_9 | VARCHAR | 0.0% | - |  |
| CAHPS_8 | VARCHAR | 0.0% | - |  |
| Measure_479 | VARCHAR | 0.0% | - |  |
| QualityID_001_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_001_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_001_MedicareCQM | VARCHAR | 0.0% | - |  |
| QualityID_112_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_112_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_112_MedicareCQM | VARCHAR | 0.0% | - |  |
| QualityID_134_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_134_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_134_MedicareCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_eCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_MIPSCQM | VARCHAR | 0.0% | - |  |
| QualityID_236_MedicareCQM | VARCHAR | 0.0% | - |  |
| PC_FLEX_ACO | VARCHAR | 0.0% | - |  |
| EarnSaveLoss_FLEX | VARCHAR | 0.0% | - |  |
| BnchmkMinExp_FLEX | VARCHAR | 0.0% | - |  |
| GenSaveLoss_FLEX | VARCHAR | 0.0% | - |  |
| PPCP_elig_count | VARCHAR | 0.0% | - |  |
| PPCP_elig_month_count | VARCHAR | 0.0% | - |  |
| PPCP_PMT_agg | VARCHAR | 0.0% | - |  |
| TOT_BASE_ADJ_agg | VARCHAR | 0.0% | - |  |
| TOT_ENH_ADJ_agg | VARCHAR | 0.0% | - |  |
| POP_ADJ_agg | VARCHAR | 0.0% | - |  |
| PRELIM_STLMNT_ADJ | VARCHAR | 0.0% | - |  |
| FINAL_STLMNT_ADJ | VARCHAR | 0.0% | - |  |
| ASSPBalance | VARCHAR | 0.0% | - |  |
| ASSPRecoup | VARCHAR | 0.0% | - |  |
| ASSPOwe | VARCHAR | 0.0% | - |  |
| source_vintage | VARCHAR | 0.0% | 2025-01-01 | catalog vintage label; joins sources.vintage |
| source_dataset_id | VARCHAR | 0.0% | 73b2ce14-351d-40ac-90ba-ec9e1f5ba80c | data.cms.gov dataset UUID; joins sources.dataset_uuid |

## sources

One row per pinned official CMS source file: catalog identity, download URL, SHA-256, bytes, HTTP Last-Modified, retrieval instant, catalog temporal coverage, row/column counts, vintage-specific data dictionary reference and performance-period note.

Rows: 52

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| table_name | VARCHAR | 0.0% | county_assigned_2016 |  |
| role | VARCHAR | 0.0% | county_beneficiaries |  |
| family_title | VARCHAR | 0.0% | Accountable Care Organization Participants |  |
| title | VARCHAR | 0.0% | Accountable Care Organization Participants : 2014-12-31 |  |
| vintage | VARCHAR | 0.0% | 2013-12-31 |  |
| dataset_uuid | VARCHAR | 0.0% | 017e6ab7-7e19-4e98-b4fa-30578b47e578 |  |
| url | VARCHAR | 0.0% | https://data.cms.gov/sites/default/files/2021-11/0194cc38-7cf3-4584-a077-0f1e... |  |
| source_file | VARCHAR | 0.0% | Number_Of_ACO_Assigned_Beneficiaries_by_County_PUF_2016_01_01.csv |  |
| bytes | BIGINT | 0.0% | 103682 |  |
| sha256 | VARCHAR | 0.0% | 009e724bc025b405367f19c8d353a87f1bf93749ee42e75dc6901576b40b69e9 |  |
| last_modified | VARCHAR | 0.0% | Fri, 08 Nov 2024 15:32:28 GMT |  |
| retrieved_utc | VARCHAR | 0.0% | 2026-12-22T23:31:01Z |  |
| catalog_modified | VARCHAR | 0.0% | 2021-11-30 |  |
| catalog_temporal_start | VARCHAR | 0.0% | 2013-01-01 |  |
| catalog_temporal_end | VARCHAR | 0.0% | 2013-12-31 |  |
| encoding | VARCHAR | 0.0% | latin-1 |  |
| rows | BIGINT | 0.0% | 109900 |  |
| cols | INTEGER | 0.0% | 10 |  |
| dictionary_title | VARCHAR | 0.0% | ACO Participants Data Dictionary 2014-2022 |  |
| dictionary_page | VARCHAR | 0.0% | https://data.cms.gov/resources/aco-participants-data-dictionary |  |
| dictionary_file_url | VARCHAR | 0.0% | https://data.cms.gov/sites/default/files/2022-01/SSP_ACO_Participants_Data_Di... |  |
| period_note | VARCHAR | 0.0% |  |  |
