-- DFG DEEP FINANCE GROUP - Database Migration 002: Financial Accounts
-- SQLite-compatible migration for Cloudflare D1

-- Create account_types table
CREATE TABLE IF NOT EXISTS account_types (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    code TEXT NOT NULL,
    description TEXT,
    is_default BOOLEAN NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Create financial_accounts table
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

-- Create account_balance_snapshots table
CREATE TABLE IF NOT EXISTS account_balance_snapshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_id INTEGER NOT NULL,
    balance_paise INTEGER NOT NULL,
    snapshot_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_snapshots_account FOREIGN KEY (account_id) REFERENCES financial_accounts(id) ON DELETE CASCADE
);

-- Create account_reconciliations table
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

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_accounts_user ON financial_accounts(user_id);
CREATE INDEX IF NOT EXISTS idx_accounts_type ON financial_accounts(account_type_id);
CREATE INDEX IF NOT EXISTS idx_accounts_active ON financial_accounts(is_active);
CREATE INDEX IF NOT EXISTS idx_snapshots_account ON account_balance_snapshots(account_id);
CREATE INDEX IF NOT EXISTS idx_snapshots_date ON account_balance_snapshots(snapshot_date);
CREATE INDEX IF NOT EXISTS idx_reconciliations_account ON account_reconciliations(account_id);
CREATE INDEX IF NOT EXISTS idx_reconciliations_status ON account_reconciliations(status);

-- Migration 002 complete
SELECT 'Migration 002: Financial accounts tables created' AS status;