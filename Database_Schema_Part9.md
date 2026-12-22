# DFG DEEP FINANCE GROUP - Database Schema - Part 9: Automation and Notifications

## 1. Calculation Rules
CREATE TABLE IF NOT EXISTS calculation_rules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    rule_type TEXT NOT NULL,
    description TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_rules_name ON calculation_rules(name);
CREATE INDEX idx_rules_type ON calculation_rules(rule_type);
CREATE INDEX idx_rules_active ON calculation_rules(is_active);

### 2. Calculation Rule Versions
CREATE TABLE IF NOT EXISTS calculation_rule_versions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rule_id INTEGER NOT NULL,
    version_number TEXT NOT NULL,
    formula TEXT NOT NULL,
    description TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    effective_from DATE NOT NULL,
    effective_until DATE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_versions_rule ON calculation_rule_versions(rule_id);
CREATE INDEX idx_versions_active ON calculation_rule_versions(is_active);
CREATE INDEX idx_versions_effective ON calculation_rule_versions(effective_from);

### 3. Calculation History
CREATE TABLE IF NOT EXISTS calculation_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rule_id INTEGER NOT NULL,
    input_parameters JSON NOT NULL,
    result_paise INTEGER NOT NULL DEFAULT 0,
    calculation_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    calculated_by INTEGER,
    notes TEXT
);

CREATE INDEX idx_history_rule ON calculation_history(rule_id);
CREATE INDEX idx_history_date ON calculation_history(calculation_date);
CREATE INDEX idx_history_calculator ON calculation_history(calculated_by);

## 4. Reminders
CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    reminder_type TEXT NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    target_date TIMESTAMP NOT NULL,
    related_entity_type TEXT NOT NULL,
    related_entity_id INTEGER NOT NULL,
    channel TEXT NOT NULL,
    is_sent BOOLEAN NOT NULL DEFAULT FALSE,
    sent_at TIMESTAMP,
    snooze_until TIMESTAMP,
    dismissed BOOLEAN NOT NULL DEFAULT FALSE,
    dismissed_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_reminder_channel CHECK (channel IN ('in_app', 'browser', 'email', 'whatsapp'))
);

CREATE INDEX idx_reminders_user ON reminders(user_id);
CREATE INDEX idx_reminders_type ON reminders(reminder_type);
CREATE INDEX idx_reminders_target ON reminders(target_date);
CREATE INDEX idx_reminders_entity ON reminders(related_entity_type, related_entity_id);
CREATE INDEX idx_reminders_channel ON reminders(channel);

### 5. Notification Logs
CREATE TABLE IF NOT EXISTS notification_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reminder_id INTEGER NOT NULL,
    sent_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    delivery_status TEXT NOT NULL DEFAULT 'pending',
    delivery_error TEXT,
    delivered_to TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_notilogs_reminder ON notification_logs(reminder_id);
CREATE INDEX idx_notilogs_status ON notification_logs(delivery_status);
CREATE INDEX idx_notilogs_sent ON notification_logs(sent_at);

### 6. Recurring Jobs
CREATE TABLE IF NOT EXISTS recurring_jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    cron_expression TEXT NOT NULL,
    last_run_at TIMESTAMP,
    next_run_at TIMESTAMP,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_jobs_name ON recurring_jobs(name);
CREATE INDEX idx_jobs_active ON recurring_jobs(is_active);