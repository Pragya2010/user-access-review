# User Access Review Audit

A Python script that audits user accounts against employee records (dummy data).

## Run
    python my_audit.py

Results are saved to `findings.csv`. The audit date is fixed at 2026-12-27.

## Admin access rule
- IT Administrator: admin on any application
- DevOps Engineer: admin on AWS and GitHub only
- All other roles: no admin access

## Checks (active accounts only)
1. Leaver with an active account
2. Login after the leaving date
3. Unjustified admin access
4. Account with no owner
5. Account unused for 90+ days, or never used
