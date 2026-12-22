# DFG DEEP FINANCE GROUP - Database Schema - Part 5a: Rental Management (Continued)

## 1. Rent Schedules
CREATE TABLE IF NOT EXISTS rent_schedules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rental_unit_id INTEGER NOT NULL,
    charge_date INTEGER NOT NULL DEFAULT 5,
    due_date INTEGER NOT NULL DEFAULT 5,
    grace_period_days INTEGER NOT NULL DEFAULT 0,
    late_fee_type TEXT NOT NULL DEFAULT 'none',
    late_fee_amount INTEGER NOT NULL DEFAULT 0,
    late_fee_maximum INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_late_fee_type CHECK (late_fee_type IN ('none', 'fixed', 'daily', 'monthly'))
);

CREATE INDEX idx_schedules_unit ON rent_schedules(rental_unit_id);
CREATE INDEX idx_schedules_due ON rent_schedules(due_date);

### 2. Rent Charges (generated per period)
CREATE TABLE IF NOT EXISTS rent_charges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rental_unit_id INTEGER NOT NULL,
    charge_period_start DATE NOT NULL,
    charge_period_end DATE NOT NULL,
    rent_amount INTEGER NOT NULL DEFAULT 0,
    late_fee_amount INTEGER NOT NULL DEFAULT 0,
    total_outstanding INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'unpaid',
    generated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_charge_status CHECK (status IN ('unpaid', 'partial', 'paid', 'write_off'))
);

CREATE INDEX idx_charges_unit ON rent_charges(rental_unit_id);
CREATE INDEX idx_charges_period ON rent_charges(charge_period_start, charge_period_end);
CREATE INDEX idx_charges_status ON rent_charges(status);

### 3. Rent Payments
CREATE TABLE IF NOT EXISTS rent_payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rent_charge_id INTEGER NOT NULL,
    payment_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payment_amount INTEGER NOT NULL DEFAULT 0,
    payment_method TEXT NOT NULL,
    reference_number TEXT,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_payments_charge ON rent_payments(rent_charge_id);
CREATE INDEX idx_payments_date ON rent_payments(payment_date);

### 4. Rent Payment Allocations
CREATE TABLE IF NOT EXISTS rent_payment_allocations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rent_payment_id INTEGER NOT NULL,
    rent_charge_id INTEGER NOT NULL,
    allocated_amount INTEGER NOT NULL DEFAULT 0,
    allocated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_allocations_payment FOREIGN KEY (rent_payment_id) REFERENCES rent_payments(id) ON DELETE CASCADE,
    CONSTRAINT fk_allocations_charge FOREIGN KEY (rent_charge_id) REFERENCES rent_charges(id)
);

CREATE INDEX idx_allocations_payment ON rent_payment_allocations(rent_payment_id);
CREATE INDEX idx_allocations_charge ON rent_payment_allocations(rent_charge_id);

### 5. Security Deposits
CREATE TABLE IF NOT EXISTS security_deposits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rental_unit_id INTEGER NOT NULL,
    deposit_amount INTEGER NOT NULL DEFAULT 0,
    deposit_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status TEXT NOT NULL DEFAULT 'held',
    adjustment_reason TEXT,
    adjustment_date DATE,
    returned_at TIMESTAMP,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_deposits_unit ON security_deposits(rental_unit_id);
CREATE INDEX idx_deposits_status ON security_deposits(status);

### 6. Rent Revisions
CREATE TABLE IF NOT EXISTS rent_revisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rental_unit_id INTEGER NOT NULL,
    old_monthly_rent INTEGER NOT NULL DEFAULT 0,
    new_monthly_rent INTEGER NOT NULL DEFAULT 0,
    revision_date DATE NOT NULL,
    effective_date DATE NOT NULL,
    reason TEXT,
    approved_by INTEGER,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_revisions_approver FOREIGN KEY (approved_by) REFERENCES users(id)
);

CREATE INDEX idx_revisions_unit ON rent_revisions(rental_unit_id);
CREATE INDEX idx_revisions_effective ON rent_revisions(effective_date);