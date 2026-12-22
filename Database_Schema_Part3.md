# DFG DEEP FINANCE GROUP - Database Schema - Part 3: Core Double-Entry Accounting

## 1. Transaction Categories

### 2.1 transaction_categories Table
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

CREATE INDEX idx_categories_name ON transaction_categories(name);
CREATE INDEX idx_categories_type ON transaction_categories(type);
CREATE INDEX idx_categories_parent ON transaction_categories(parent_id);

### 2.2 Core: Transactions (transaction header)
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

CREATE INDEX idx_transactions_ref ON transactions(reference_number);
CREATE INDEX idx_transactions_date ON transactions(transaction_date);
CREATE INDEX idx_transactions_status ON transactions(status);
CREATE INDEX idx_transactions_createdby ON transactions(created_by);

### 2.3 Core: Journal Entries (double-entry header)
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

CREATE INDEX idx_journal_transaction ON journal_entries(transaction_id);
CREATE INDEX idx_journal_entry_date ON journal_entries(entry_date);
CREATE INDEX idx_journal_balanced ON journal_entries(is_balanced);

### 2.4 Core: Journal Lines (individual debit/credit)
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

CREATE INDEX idx_lines_entry ON journal_lines(journal_entry_id);
CREATE INDEX idx_lines_account ON journal_lines(account_id);
CREATE INDEX idx_lines_order ON journal_lines(journal_entry_id, line_order);