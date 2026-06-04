# Data Quality Report

## Purpose
Document the automated data checks used to keep the dashboard reliable.

## Current checks
- Required files exist.
- Required columns exist.
- Primary keys are unique.
- UAT records reference valid change IDs.
- Defects reference valid changes.
- Risk scores equal likelihood multiplied by impact.
- Incident resolution hours are positive.

## Why this matters
Operations reporting is only credible when the underlying data is complete, consistent, and traceable. This project uses validation scripts and GitHub Actions to demonstrate basic data governance.
