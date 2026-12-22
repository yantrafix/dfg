-- DFG DEEP FINANCE GROUP - Database Migration 003: Core Double-Entry Accounting
-- SQLite-compatible migration for Cloudflare D1

-- Create transaction_categories table
CREATE TABLE IF NOT EXISTS transaction_categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL DEFAULT 'expense',
    is_system BOOLEAN NOT NULL DEFAULT 0,
    parent_id INTEGER,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_category_type CHECK (type IN ('income', 'expense', 'asset', 'liability', 'transfer')),
    CONSTRAINT fk_category_parent FOREIGN KEY (parent_id) REFERENCES transaction_categories(id)
);

-- Create transactions table
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reference_number TEXT UNIQUE NOT NULL,
    description TEXT NOT NULL,
    narration TEXT,
    status TEXT NOT NULL DEFAULT 'posted',
    transaction_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    posted_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER,
    CONSTRAINT chk_transaction_status CHECK (status IN ('posted', 'pending', 'reversed'))
);

-- Create indexes for transactions
CREATE INDEX IF NOT EXISTS idx_transactions_ref ON transactions(reference_number);
CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(transaction_date);
CREATE INDEX IF NOT EXISTS idx_transactions_status ON transactions(status);
CREATE INDEX IF NOT EXISTS idx_transactions_createdby ON transactions(created_by);

-- Create journal_entries table (double-entry header)
CREATE TABLE IF NOT EXISTS journal_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    transaction_id INTEGER NOT NULL,
    reference_number TEXT NOT NULL,
    entry_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    description TEXT NOT NULL,
    is_balanced BOOLEAN NOT NULL DEFAULT 0,
    total_debits INTEGER NOT NULL DEFAULT 0,
    total_credits INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_journal_balanced CHECK (total_debits = total_credits)
);

-- Create indexes for journal_entries
CREATE INDEX IF NOT EXISTS idx_journal_transaction ON journal_entries(transaction_id);
CREATE INDEX IF NOT EXISTS idx_journal_entry_date ON journal_entries(entry_date);
CREATE INDEX IF NOT EXISTS idx_journal_balanced ON journal_entries(is_balanced);

-- Create journal_lines table (individual debit/credit entries)
CREATE TABLE IF NOT EXISTS journal_lines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    journal_entry_id INTEGER NOT NULL,
    account_id INTEGER NOT NULL,
    debit_amount INTEGER NOT NULL DEFAULT 0,
    credit_amount INTEGER NOT NULL DEFAULT 0,
    description TEXT,
    line_order INTEGER NOT NULL,
    CONSTRAINT chk_line_amounts CHECK (debit_amount = 0 OR credit_amount = 0),
    CONSTRAINT fk_lines_entry FOREIGN KEY (journal_entry_id) REFERENCES journal_entries(id) ON DELETE CASCADE,
    CONSTRAINT fk_lines_account FOREIGN KEY (account_id) REFERENCES financial_accounts(id)
);

-- Create indexes for journal_lines
CREATE INDEX IF NOT EXISTS idx_lines_entry ON journal_lines(journal_entry_id);
CREATE INDEX IF NOT EXISTS idx_lines_account ON journal_lines(account_id);
CREATE INDEX IF NOT EXISTS idx_lines_order ON journal_lines(journal_entry_id, line_order);

-- Migration 003 complete
SELECT 'Migration 003: Core double-entry accounting tables created' AS status;