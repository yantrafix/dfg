# DFG DEEP FINANCE GROUP - Database Schema - Part 5b: Lending and Borrowing

## 7. Loans (Lending and Borrowing)
CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    counterparty_name TEXT NOT NULL,
    counterparty_type TEXT NOT NULL,
    principal_amount INTEGER NOT NULL DEFAULT 0,
    outstanding_principal INTEGER NOT NULL DEFAULT 0,
    interest_rate DECIMAL NOT NULL,
    interest_calculation_method TEXT NOT NULL DEFAULT 'simple',
    interest_accrued INTEGER NOT NULL DEFAULT 0,
    interest_received INTEGER NOT NULL DEFAULT 0,
    start_date DATE NOT NULL,
    end_date DATE,
    status TEXT NOT NULL DEFAULT 'active',
    is_lent BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_loan_status CHECK (status IN ('active', 'closed', 'defaulted')),
    CONSTRAINT chk_interest_method CHECK (interest_calculation_method IN ('simple', 'compound', 'daily'))
);

CREATE INDEX idx_loans_user ON loans(user_id);
CREATE INDEX idx_loans_counterparty ON loans(counterparty_name);
CREATE INDEX idx_loans_status ON loans(status);
CREATE INDEX idx_loans_lent ON loans(is_lent);

### 8. Loan Terms
CREATE TABLE IF NOT EXISTS loan_terms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_id INTEGER NOT NULL,
    term_type TEXT NOT NULL,
    term_value INTEGER NOT NULL,
    interest_per_period DECIMAL NOT NULL,
    principal_per_period INTEGER NOT NULL DEFAULT 0,
    start_date DATE NOT NULL,
    end_date DATE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_loanterms_loan ON loan_terms(loan_id);
CREATE INDEX idx_loanterms_active ON loan_terms(is_active);

### 9. Loan Schedules
CREATE TABLE IF NOT EXISTS loan_schedules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_term_id INTEGER NOT NULL,
    scheduled_date DATE NOT NULL,
    scheduled_principal INTEGER NOT NULL DEFAULT 0,
    scheduled_interest INTEGER NOT NULL DEFAULT 0,
    scheduled_total INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_schedules_term ON loan_schedules(loan_term_id);
CREATE INDEX idx_schedules_date ON loan_schedules(scheduled_date);
CREATE INDEX idx_schedules_status ON loan_schedules(status);

### 10. Loan Payments
CREATE TABLE IF NOT EXISTS loan_payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_id INTEGER NOT NULL,
    payment_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payment_amount INTEGER NOT NULL DEFAULT 0,
    payment_method TEXT NOT NULL,
    reference_number TEXT,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_payments_loan ON loan_payments(loan_id);
CREATE INDEX idx_payments_date ON loan_payments(payment_date);

### 11. Loan Payment Allocations
CREATE TABLE IF NOT EXISTS loan_payment_allocations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_payment_id INTEGER NOT NULL,
    loan_id INTEGER NOT NULL,
    allocated_principal INTEGER NOT NULL DEFAULT 0,
    allocated_interest INTEGER NOT NULL DEFAULT 0,
    allocated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_allocationslp_payment FOREIGN KEY (loan_payment_id) REFERENCES loan_payments(id) ON DELETE CASCADE,
    CONSTRAINT fk_allocationslp_loan FOREIGN KEY (loan_id) REFERENCES loans(id)
);

CREATE INDEX idx_allocationslp_payment ON loan_payment_allocations(loan_payment_id);
CREATE INDEX idx_allocationslp_loan ON loan_payment_allocations(loan_id);

### 12. Interest Records
CREATE TABLE IF NOT EXISTS interest_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_id INTEGER NOT NULL,
    calculation_date DATE NOT NULL,
    principal_considered INTEGER NOT NULL DEFAULT 0,
    interest_amount INTEGER NOT NULL DEFAULT 0,
    calculation_method TEXT NOT NULL,
    days_in_period INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_interests_loan ON interest_records(loan_id);
CREATE INDEX idx_interests_date ON interest_records(calculation_date);

### 13. Interest Calculation History
CREATE TABLE IF NOT EXISTS interest_calculation_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_id INTEGER NOT NULL,
    original_principal INTEGER NOT NULL DEFAULT 0,
    original_rate DECIMAL NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE,
    method TEXT NOT NULL,
    result_paise INTEGER NOT NULL DEFAULT 0,
    formula_version TEXT NOT NULL DEFAULT '1.0',
    calculation_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    notes TEXT
);

CREATE INDEX idx_calchistory_loan ON interest_calculation_history(loan_id);
CREATE INDEX idx_calchistory_date ON interest_calculation_history(calculation_date);