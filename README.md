# Operations Change, UAT & Compliance Dashboard

A portfolio-ready operations lab that demonstrates process improvement, system-change tracking, User Acceptance Testing (UAT), production support, compliance evidence, contract/agreement tracking, metrics reporting, and audit readiness.

This project is designed to align with roles such as:

- Operations Analyst
- Business Operations Specialist
- System Support Analyst
- UAT Analyst
- Production Support Analyst
- Compliance Operations Analyst
- Business Process Analyst
- Technical Operations Specialist
- Implementation Support Specialist
- Legal Operations Specialist

## Project Story

This lab simulates a business operations team responsible for managing operational changes across Finance, Sales, Compliance, Law, Business Analysis, and Technical Support. The team must receive change requests, assess risk, define UAT test cases, resolve defects, track production incidents, maintain contract/agreement reviews, document compliance evidence, and report operational performance to leadership.

The dashboard uses mock data, but the workflows are based on real-world operations support patterns: intake, triage, testing, approval, implementation, production support, reporting, audit, and training.

## Skills Demonstrated

| Job Requirement | Project Evidence |
|---|---|
| Create, analyze, and maintain procedures/processes | SOPs, workflow docs, training guide |
| Identify and implement efficiency improvements | Metrics dashboard, improvement backlog, monthly ops review |
| Lead/facilitate operations-based projects | Change request lifecycle and status tracking |
| Support system changes and remediations | Change tracker, incident log, defect tracking |
| Support product/system enhancements and launches | UAT test plan, release readiness checklist |
| Legal and compliance updates | Compliance checklist, contract/agreement tracker, audit log |
| User Acceptance Testing | UAT test cases, pass/fail status, defect links |
| Technical training support | Training guide and demo script |
| Daily production support | Incident log, SLA tracking, support guide |
| Reporting, metrics, analytics, and auditing | Dashboard, sample reports, audit evidence |
| Internal business partner support | Finance, Sales, Compliance, Law, BA, Technical Support examples |

## Dashboard Features

The Streamlit dashboard includes:

- Executive KPI scorecards
- Change request status dashboard
- Risk and business area breakdowns
- UAT pass/fail and defect tracking
- Production support incident metrics
- SLA compliance reporting
- Contract/agreement review status
- Compliance control completion
- Audit trail viewer
- Operational risk heatmap
- CSV data viewer and export-ready tables

## Repository Structure

```text
operations-change-uat-compliance-dashboard/
├── README.md
├── docs/
│   ├── SOP-change-management.md
│   ├── UAT-test-plan.md
│   ├── production-support-guide.md
│   ├── compliance-audit-checklist.md
│   ├── training-guide.md
│   ├── data-dictionary.md
│   ├── demo-script.md
│   ├── business-case.md
│   └── architecture.md
├── data/
│   ├── change_requests.csv
│   ├── uat_test_cases.csv
│   ├── incidents.csv
│   ├── contracts_agreements.csv
│   └── audit_log.csv
├── dashboard/
│   ├── app.py
│   └── requirements.txt
├── reports/
│   ├── sample-metrics-summary.md
│   └── monthly-operations-review.md
├── scripts/
│   └── validate_data.py
├── tests/
│   └── test_data_quality.py
├── screenshots/
│   └── dashboard-preview.png
├── .github/
│   └── workflows/
│       └── validate-data.yml
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── .gitignore
└── LICENSE
```

## Quick Start

### Option 1: Run locally with Python

```bash
cd operations-change-uat-compliance-dashboard
python3 -m venv .venv
source .venv/bin/activate
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```

### Option 2: Run with Docker Compose

```bash
cd operations-change-uat-compliance-dashboard
docker compose up --build
```

Then open the local Streamlit URL shown in the terminal.

## Validate the Data

```bash
python scripts/validate_data.py
```

Or run:

```bash
make validate
```

The validation script checks required files, required columns, duplicate IDs, status values, date formats, SLA flags, and relationships between change requests, UAT cases, incidents, contracts, and the audit log.

## Suggested GitHub Repo Description

> Portfolio lab demonstrating operations change management, UAT testing, production support, compliance tracking, contract/agreement workflows, metrics reporting, audit readiness, and dashboard analytics.

## Suggested Interview Explanation

> I built an operations change, UAT, and compliance dashboard to simulate how an operations team manages system changes, process improvements, production issues, legal/compliance updates, contract reviews, and audit evidence. The project includes SOPs, UAT test plans, sample business data, production support logs, compliance controls, reporting dashboards, and a GitHub Actions data validation workflow. It demonstrates my ability to document procedures, support system changes, validate enhancements, analyze operational metrics, track remediations, and support business partners across Finance, Sales, Compliance, Law, Business Analysis, and Technical Support.

## Demo Flow

1. Open the README and explain the business problem.
2. Launch the Streamlit dashboard.
3. Walk through executive KPIs.
4. Show change requests by status, risk, and business area.
5. Open the UAT tracker and explain pass/fail validation.
6. Show incident SLA metrics and root cause trends.
7. Show compliance controls and audit evidence.
8. Open the docs folder and explain the SOP, UAT plan, support guide, and training guide.
9. Show the GitHub Actions workflow for data validation.

## Resume Bullet You Can Use

- Built an operations change, UAT, and compliance dashboard using Python, Streamlit, CSV data, GitHub Actions, and structured documentation to simulate system change tracking, process improvement, UAT validation, production support, contract/agreement review, compliance controls, audit evidence, and operational metrics reporting.
