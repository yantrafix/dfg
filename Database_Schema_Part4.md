# DFG DEEP FINANCE GROUP - Database Schema - Part 4: Rental Management

## 1. Properties
CREATE TABLE IF NOT EXISTS properties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    address TEXT,
    property_type TEXT NOT NULL,
    total_units INTEGER NOT NULL DEFAULT 0,
    is_active BOOLEAN NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_properties_active ON properties(is_active);
CREATE INDEX idx_properties_type ON properties(property_type);

### 2. Rental Units
CREATE TABLE IF NOT EXISTS rental_units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    property_id INTEGER NOT NULL,
    unit_number TEXT NOT NULL,
    unit_type TEXT NOT NULL,
    monthly_rent INTEGER NOT NULL DEFAULT 0,
    current_tenant_id INTEGER,
    status TEXT NOT NULL DEFAULT 'available',
    due_date INTEGER NOT NULL DEFAULT 5,
    security_deposit INTEGER NOT NULL DEFAULT 0,
    lease_start_date DATE,
    lease_end_date DATE,
    rent_revision_date DATE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_unit_status CHECK (status IN ('available', 'occupied', 'reserved', 'maintenance', 'inactive')),
    CONSTRAINT chk_due_date CHECK (due_date >= 1 AND due_date <= 31)
);

CREATE INDEX idx_units_tenant ON rental_units(current_tenant_id);
CREATE INDEX idx_units_status ON rental_units(status);
CREATE INDEX idx_units_property ON rental_units(property_id);
CREATE INDEX idx_units_status_due ON rental_units(status, due_date);

### 3. Tenants
CREATE TABLE IF NOT EXISTS tenants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    contact_id INTEGER,
    name TEXT NOT NULL,
    mobile_number TEXT NOT NULL,
    email TEXT,
    identity_document_reference TEXT,
    emergency_contact_name TEXT,
    emergency_contact_mobile TEXT,
    address TEXT,
    joined_date DATE NOT NULL,
    left_date DATE,
    status TEXT NOT NULL DEFAULT 'active',
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_tenant_status CHECK (status IN ('active', 'terminated', 'expired'))
);

CREATE INDEX idx_tenants_user ON tenants(user_id);
CREATE INDEX idx_tenants_contact ON tenants(contact_id);
CREATE INDEX idx_tenants_status ON tenants(status);

### 4. Leases
CREATE TABLE IF NOT EXISTS leases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rental_unit_id INTEGER NOT NULL,
    tenant_id INTEGER NOT NULL,
    lease_start_date DATE NOT NULL,
    lease_end_date DATE NOT NULL,
    monthly_rent INTEGER NOT NULL DEFAULT 0,
    security_deposit INTEGER NOT NULL DEFAULT 0,
    advance_rent INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'active',
    terms_conditions TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_lease_dates CHECK (lease_end_date > lease_start_date),
    CONSTRAINT chk_lease_status CHECK (status IN ('active', 'terminated', 'expired'))
);

CREATE INDEX idx_leases_unit ON leases(rental_unit_id);
CREATE INDEX idx_leases_tenant ON leases(tenant_id);
CREATE INDEX idx_leases_status ON leases(status);