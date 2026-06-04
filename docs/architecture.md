# Architecture

```mermaid
flowchart LR
    CSV[CSV Operational Data] --> Loader[Python/Pandas Data Loader]
    Loader --> Streamlit[Streamlit Dashboard]
    Streamlit --> Exec[Executive Overview]
    Streamlit --> Change[Change Operations]
    Streamlit --> UAT[UAT & Defects]
    Streamlit --> Support[Production Support]
    Streamlit --> Audit[Compliance & Audit]
    Streamlit --> Contracts[Contracts & Agreements]
    Streamlit --> Partners[Business Partner Analytics]
    CSV --> Validate[Data Validation Script]
    Validate --> GHA[GitHub Actions]
    CSV --> Reports[Markdown/HTML Reports]
```

## Design choices

- CSV files keep the project easy to inspect and demo.
- Streamlit provides a fast interactive dashboard without a heavy frontend stack.
- GitHub Actions validates data quality on every push.
- Markdown reports document executive communication and operational review skills.
- Static screenshots help recruiters understand the project without running it.
