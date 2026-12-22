# DFG DEEP FINANCE GROUP - Database Schema - Part 6: People and Settlements

## 1. Contacts
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    name TEXT NOT NULL,
    mobile_number TEXT,
    email TEXT,
    relationship_type TEXT NOT NULL DEFAULT 'friend',
    identity_document_reference TEXT,
    emergency_contact_name TEXT,
    emergency_contact_mobile TEXT,
    address TEXT,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_contacts_user ON contacts(user_id);
CREATE INDEX idx_contacts_name ON contacts(name);
CREATE INDEX idx_contacts_mobile ON contacts(mobile_number);

### 2. Contact Relationships
CREATE TABLE IF NOT EXISTS contact_relationships (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id_1 INTEGER NOT NULL,
    contact_id_2 INTEGER NOT NULL,
    relationship_type TEXT NOT NULL,
    strength INTEGER NOT NULL DEFAULT 5,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_self_ref CHECK (contact_id_1 <> contact_id_2)
);

CREATE INDEX idx_rel_contact1 ON contact_relationships(contact_id_1);
CREATE INDEX idx_rel_contact2 ON contact_relationships(contact_id_2);
CREATE INDEX idx_rel_type ON contact_relationships(relationship_type);

### 3. Contact Transactions
CREATE TABLE IF NOT EXISTS contact_transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id INTEGER NOT NULL,
    transaction_type TEXT NOT NULL,
    amount_paise INTEGER NOT NULL DEFAULT 0,
    transaction_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    description TEXT,
    is_settled BOOLEAN NOT NULL DEFAULT FALSE,
    settled_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tx_contact ON contact_transactions(contact_id);
CREATE INDEX idx_tx_type ON contact_transactions(transaction_type);
CREATE INDEX idx_tx_date ON contact_transactions(transaction_date);
CREATE INDEX idx_tx_settled ON contact_transactions(is_settled);

### 4. Settlements
CREATE TABLE IF NOT EXISTS settlements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id INTEGER NOT NULL,
    settlement_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    total_given INTEGER NOT NULL DEFAULT 0,
    total_received INTEGER NOT NULL DEFAULT 0,
    net_balance_paise INTEGER NOT NULL DEFAULT 0,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'open',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_settlement_status CHECK (status IN ('open', 'closed', 'disputed'))
);

CREATE INDEX idx_settlements_contact ON settlements(contact_id);
CREATE INDEX idx_settlements_status ON settlements(status);

### 5. Item Records
CREATE TABLE IF NOT EXISTS item_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id INTEGER,
    owner_id INTEGER,
    name TEXT NOT NULL,
    description TEXT,
    item_type TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'owned',
    purchase_value INTEGER NOT NULL DEFAULT 0,
    purchase_date DATE,
    current_value INTEGER NOT NULL DEFAULT 0,
    owner_percentage DECIMAL NOT NULL DEFAULT 1.0,
    lent_to TEXT,
    borrowed_from TEXT,
    expected_return_date DATE,
    actual_return_date DATE,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_item_status CHECK (status IN ('owned', 'lent', 'borrowed', 'returned', 'gifted', 'lost', 'stolen'))
);

CREATE INDEX idx_items_owner ON item_records(owner_id);
CREATE INDEX idx_items_contact ON item_records(contact_id);
CREATE INDEX idx_items_status ON item_records(status);

### 6. Item Movements
CREATE TABLE IF NOT EXISTS item_movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id INTEGER NOT NULL,
    from_entity INTEGER,
    to_entity INTEGER,
    movement_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    movement_type TEXT NOT NULL,
    notes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_movements_item ON item_movements(item_id);
CREATE INDEX idx_movements_date ON item_movements(movement_date);
CREATE INDEX idx_movements_type ON item_movements(movement_type);