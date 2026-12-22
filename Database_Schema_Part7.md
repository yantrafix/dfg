# DFG DEEP FINANCE GROUP - Database Schema - Part 7: Personal Expenses and Budgets

## 1. Expense Categories
CREATE TABLE IF NOT EXISTS expense_categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL DEFAULT 'expense',
    is_system BOOLEAN NOT NULL DEFAULT 1,
    parent_id INTEGER,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_categories_name ON expense_categories(name);
CREATE INDEX idx_categories_type ON expense_categories(type);
CREATE INDEX idx_categories_parent ON expense_categories(parent_id);

### 2. Expenses
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL,
    description TEXT NOT NULL,
    amount_paise INTEGER NOT NULL DEFAULT 0,
    payment_method TEXT NOT NULL,
    transaction_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    receipt_attachment TEXT,
    notes TEXT,
    created_by INTEGER,
    CONSTRAINT chk_expense_amount CHECK (amount_paise >= 0)
);

CREATE INDEX idx_expenses_category ON expenses(category_id);
CREATE INDEX idx_expenses_date ON expenses(transaction_date);
CREATE INDEX idx_expenses_createdby ON expenses(created_by);

### 3. Budgets
CREATE TABLE IF NOT EXISTS budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER,
    user_id INTEGER NOT NULL,
    budget_amount_paise INTEGER NOT NULL DEFAULT 0,
    period_start_day INTEGER NOT NULL DEFAULT 1,
    period_end_day INTEGER NOT NULL DEFAULT 28,
    is_recurring BOOLEAN NOT NULL DEFAULT TRUE,
    alert_percentage INTEGER NOT NULL DEFAULT 80,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_budgets_user ON budgets(user_id);
CREATE INDEX idx_budgets_category ON budgets(category_id);
CREATE INDEX idx_budgets_active ON budgets(is_active);
CREATE INDEX idx_budgets_alert ON budgets(alert_percentage);

### 4. Budget Periods
CREATE TABLE IF NOT EXISTS budget_periods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    budget_id INTEGER NOT NULL,
    period_start DATE NOT NULL,
    period_end DATE NOT NULL,
    spent_amount_paise INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_budgetperiods_budget ON budget_periods(budget_id);
CREATE INDEX idx_budgetperiods_dates ON budget_periods(period_start, period_end);

### 5. Recurring Expenses
CREATE TABLE IF NOT EXISTS recurring_expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    amount_paise INTEGER NOT NULL DEFAULT 0,
    frequency TEXT NOT NULL,
    next_due_date DATE NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_recurring_user ON recurring_expenses(user_id);
CREATE INDEX idx_recurring_next ON recurring_expenses(next_due_date);
CREATE INDEX idx_recurring_active ON recurring_expenses(is_active);