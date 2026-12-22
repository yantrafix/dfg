# DFG DEEP FINANCE GROUP - Architecture Document

## 1. Overview
Comprehensive personal finance and wealth management platform on Cloudflare Workers Python.

## 2. System Architecture
- Modular monolith: single app, independent business modules
- Shared financial engine: all modules use central engine, no independent balances
- 9 layered architecture: API, Auth, Business Logic, Financial Engine, Accounting, DB Access, Automation, Notifications, Reporting

## 3. Technology Stack
- Python 3.12, Flask, Pydantic, Python Decimal
- Cloudflare D1 (SQLite), R2, Workers KV, Queues, Cron Triggers
- React, TypeScript, Vite, Tailwind CSS, shadcn/ui, Recharts

## 4. Database Design Philosophy
- SQLite-compatible SQL for Cloudflare D1
- Parameterized queries, foreign keys, indexes, unique constraints
- Transactions for financial posting
- Money as integer paise, no floating-point

## 5. API Design Summary
BASE: /api/v1/auth, /api/v1/users, /api/v1/accounts, /api/v1/transactions, /api/v1/ledger, /api/v1/properties, /api/v1/rental-units, /api/v1/tenants, /api/v1/leases, /api/v1/rent, /api/v1/loans, /api/v1/interest, /api/v1/contacts, /api/v1/settlements, /api/v1/expenses, /api/v1/budgets, /api/v1/assets, /api/v1/liabilities, /api/v1/calculators, /api/v1/reminders, /api/v1/notifications, /api/v1/reports, /api/v1/documents

Response format: { success, data, meta }

## 6. Security Design
- Argon2 password hashing, refresh token rotation
- RBAC, resource-level permissions
- SQL parameterized queries, input validation
- Audit logging, Cloudflare Secrets

## 7. Deployment Architecture
- Cloudflare Free Tier: Workers, D1, R2, Queues, Cron, KV limitations
- Wrangler configuration for environment-specific settings
- Secret management via Workers Secrets
- Local development with environment variables

## 8. Development Roadmap Summary
### Phase 1 (Completed): Architecture & Planning
### Phase 2: Backend Foundation - Flask app, D1 integration, auth
### Phase 3: Core Finance Engine - Accounts, transactions, ledger
### Phase 4: Business Modules - Rental, lending, people, expenses
### Phase 5: Automation - Calculators, scheduled jobs, reminders
### Phase 6: Reports - Financial summaries, rental reports, net worth
### Phase 7: Frontend - React app, dashboards, module screens
### Phase 8: Testing & Deployment - Unit tests, integration tests, deploy

## 9. Known Constraints (Free Tier)
- D1: Limited storage (~10MB) and query operations
- R2: Limited storage/bandwidth, no free tier for large files
- Queues: Limited task invocations per month
- Cron: Limited monthly invocations
- Workers: Cold start latency
- No PostgreSQL features (must use SQLite-compatible SQL)

## 10. Migration Path to PostgreSQL
- All SQL is SQLite-compatible
- No PostgreSQL-specific features used initially
- Foreign key constraints supported
- Indexes supported
- Transactions supported
- Parameterized queries used throughout
- Decision to migrate driven by data volume, not feature gaps