# DFG DEEP FINANCE GROUP - Database Schema - Part 8: Assets and Liabilities

## 1. Assets
CREATE TABLE IF NOT EXISTS assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    asset_type TEXT NOT NULL,
    current_estimated_value INTEGER NOT NULL DEFAULT 0,
    purchase_value INTEGER NOT NULL DEFAULT 0,
    purchase_date DATE,
    ownership_percentage DECIMAL NOT NULL DEFAULT 1.0,
    status TEXT NOT NULL DEFAULT 'active',
    location TEXT,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_asset_type CHECK (asset_type IN ('cash', 'property', 'vehicle', 'investment', 'gold', 'receivable', 'other')),
    CONSTRAINT chk_ownership_pct CHECK (ownership_percentage > 0 AND ownership_percentage <= 100)
);

CREATE INDEX idx_assets_user ON assets(user_id);
CREATE INDEX idx_assets_type ON assets(asset_type);
CREATE INDEX idx_assets_status ON assets(status);
CREATE INDEX idx_assets_ownership ON assets(ownership_percentage);

### 2. Asset Valuations
CREATE TABLE IF NOT EXISTS asset_valuations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_id INTEGER NOT NULL,
    valued_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    estimated_value_paise INTEGER NOT NULL DEFAULT 0,
    valuation_method TEXT NOT NULL,
    valued_by INTEGER,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_valuations_asset ON asset_valuations(asset_id);
CREATE INDEX idx_valuations_date ON asset_valuations(valued_at);
CREATE INDEX idx_valuations_method ON asset_valuations(valuation_method);

### 3. Asset Movements
CREATE TABLE IF NOT EXISTS asset_movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_id INTEGER NOT NULL,
    movement_type TEXT NOT NULL,
    from_entity INTEGER,
    to_entity INTEGER,
    movement_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    value_changed_paise INTEGER NOT NULL DEFAULT 0,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_amovements_asset ON asset_movements(asset_id);
CREATE INDEX idx_amovements_date ON asset_movements(movement_date);
CREATE INDEX idx_amovements_type ON asset_movements(movement_type);

### 4. Liabilities
CREATE TABLE IF NOT EXISTS liabilities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    liability_type TEXT NOT NULL,
    original_principal INTEGER NOT NULL DEFAULT 0,
    outstanding_principal INTEGER NOT NULL DEFAULT 0,
    interest_rate DECIMAL NOT NULL,
    interest_paid INTEGER NOT NULL DEFAULT 0,
    minimum_monthly_payment INTEGER NOT NULL DEFAULT 0,
    due_day INTEGER NOT NULL DEFAULT 5,
    status TEXT NOT NULL DEFAULT 'active',
    is_short_term BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_liability_status CHECK (status IN ('active', 'closed', 'defaulted')),
    CONSTRAINT chk_due_day CHECK (due_day >= 1 AND due_day <= 31)
);

CREATE INDEX idx_liabilities_user ON liabilities(user_id);
CREATE INDEX idx_liabilities_type ON liabilities(liability_type);
CREATE INDEX idx_liabilities_status ON liabilities(status);
CREATE INDEX idx_liabilities_short_term ON liabilities(is_short_term);

### 5. Liability Payments
CREATE TABLE IF NOT EXISTS liability_payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    liability_id INTEGER NOT NULL,
    payment_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payment_amount_paise INTEGER NOT NULL DEFAULT 0,
    payment_method TEXT NOT NULL,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_lipayments_liability ON liability_payments(liability_id);
CREATE INDEX idx_lipayments_date ON liability_payments(payment_date);