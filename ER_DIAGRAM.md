# DFG DEEP FINANCE GROUP - ER Diagram Summary

## Table Groups (10 Parts Created)
1. **Identity & Security**: users, roles, permissions, user_roles
2. **Financial Accounts**: account_types, financial_accounts, balance_snapshots, reconciliations
3. **Core Accounting**: transaction_categories, transactions, journal_entries, journal_lines
4. **Rental**: properties, rental_units, tenants, leases, rent_schedules, rent_charges, rent_payments, allocations, security_deposits, rent_revisions
5. **Lending**: loans, loan_terms, loan_schedules, loan_payments, allocations, interest_records, calculation_history
6. **People**: contacts, relationships, transactions, settlements, item_records, item_movements
7. **Expenses**: expense_categories, expenses, budgets, budget_periods, recurring_expenses
8. **Assets/Liabilities**: assets, asset_valuations, asset_movements, liabilities, liability_payments
9. **Automation**: calculation_rules, rule_versions, calculation_history, reminders, notification_logs, recurring_jobs
10. **Documents**: documents, document_links, document_versions

## Key Relationships
- users ↔ roles ↔ user_roles (many-to-many)
- users ↔ financial_accounts (one-to-many)
- users ↔ transactions (created_by)
- double-entry: journal_entries balanced via journal_lines
- rental: properties → rental_units → leases → tenants
- lending: user ↔ loans ↔ loan_terms ↔ loan_schedules ↔ loan_payments
- people: contacts ↔ relationships (self-referencing) ↔ transactions ↔ settlements
- assets: user → assets → valuations → movements
- liabilities: user → liability_payments
- automation: rules → versions → history; users → reminders → notification_logs
- documents: uploader → documents → links/versions

## Money Storage
- All monetary amounts: INTEGER paise (1 INR = 100 paise)
- No floating-point for money
- DECIMAL only for interest rates and percentages

## Migration Status
- 10/10 schema parts created
- All SQLite-compatible for Cloudflare D1
- Foreign keys, indexes, unique constraints defined