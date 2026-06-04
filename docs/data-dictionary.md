# Data Dictionary

This document explains the sample datasets used by the dashboard.

## Core entity relationships

- `change_requests.csv` is the main operational change table.
- `uat_test_cases.csv` links to `change_requests.csv` using `change_id`.
- `defects.csv` links to UAT test cases and changes.
- `incidents.csv` tracks production issues that may feed future changes or remediations.
- `contracts_agreements.csv` tracks legal/contract operations.
- `audit_log.csv` tracks evidence and workflow events across changes, incidents, and agreements.
- `remediations.csv` tracks corrective and preventive actions from changes, UAT, incidents, and audits.
- `risk_register.csv` tracks operational and compliance risks.

## KPI examples

| KPI | Formula |
|---|---|
| Change Completion Rate | Implemented changes / total non-rejected changes |
| UAT Pass Rate | Pass + Retest Pass / completed UAT cases |
| SLA Compliance | SLA met incidents / total incidents |
| Audit Evidence Health | Complete + Not Required evidence records / total audit records |
| Agreement Cycle Time | Average completed date minus submitted date |
| Training Completion | Completed training records / all training records |
