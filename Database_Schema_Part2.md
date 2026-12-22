# DFG DEEP FINANCE GROUP - Database Schema - Part 2: Financial Accounts and Core Accounting

## 1. Financial Account Types

### 2.1 account_types Table
CREATE TABLE IF NOT EXISTS account_types (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    code TEXT NOT NULL,
    description TEXT,
    is_default BOOLEAN NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_accounttypes_name ON account_types(name);
CREATE INDEX idx_accounttypes_code ON account_types(code);

### 2.2 Financial Accounts
CREATE TABLE IF NOT EXISTS financial_accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    account_type_id INTEGER NOT NULL,
    currency TEXT NOT NULL DEFAULT 'INR',
    account_number TEXT,
    institution_name TEXT,
    current_balance INTEGER NOT NULL DEFAULT 0,
    available_balance INTEGER NOT NULL DEFAULT 0,
    is_active BOOLEAN NOT NULL DEFAULT 1,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_accounts_user FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_accounts_type FOREIGN KEY (account_type_id) REFERENCES account_types(id)
);

CREATE INDEX idx_accounts_user ON financial_accounts(user_id);
CREATE INDEX idx_accounts_type ON financial_accounts(account_type_id);
CREATE INDEX idx_accounts_active ON financial_accounts(is_active);

### 2.3 Account Balance Snapshots
CREATE TABLE IF NOT EXISTS account_balance_snapshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_id INTEGER NOT NULL,
    balance_paise INTEGER NOT NULL,
    snapshot_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_snapshots_account FOREIGN KEY (account_id) REFERENCES financial_accounts(id) ON DELETE CASCADE
);

CREATE INDEX idx_snapshots_account ON account_balance_snapshots(account_id);
CREATE INDEX idx_snapshots_date ON account_balance_snapshots(snapshot_date);

### 2.4 Account Reconciliations
CREATE TABLE IF NOT EXISTS account_reconciliations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_id INTEGER NOT NULL,
    statement_balance_paise INTEGER NOT NULL,
    reconciled_balance_paise INTEGER NOT NULL,
    reconciliation_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    difference_paise INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'pending',
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_reconciliations_account FOREIGN KEY (account_id) REFERENCES financial_accounts(id)
);

CREATE INDEX idx_reconciliations_account ON account_reconciliations(account_id);
CREATE INDEX idx_reconciliations_status ON account_reconciliations(status);