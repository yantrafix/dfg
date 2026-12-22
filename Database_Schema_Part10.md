# DFG DEEP FINANCE GROUP - Database Schema - Part 10: Documents

## 1. Documents
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    document_type TEXT NOT NULL,
    storage_key TEXT NOT NULL,
    mime_type TEXT NOT NULL,
    file_size INTEGER NOT NULL,
    uploader_id INTEGER,
    related_entity_type TEXT NOT NULL,
    related_entity_id INTEGER NOT NULL,
    is_public BOOLEAN NOT NULL DEFAULT FALSE,
    access_password TEXT,
    retention_policy TEXT NOT NULL DEFAULT 'keep_forever',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_documents_type ON documents(document_type);
CREATE INDEX idx_documents_uploader ON documents(uploader_id);
CREATE INDEX idx_documents_entity ON documents(related_entity_type, related_entity_id);
CREATE INDEX idx_documents_public ON documents(is_public);

### 2. Document Links
CREATE TABLE IF NOT EXISTS document_links (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id INTEGER NOT NULL,
    linked_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    linked_by INTEGER
);

CREATE INDEX idx_doclinks_document ON document_links(document_id);
CREATE INDEX idx_doclinks_entity ON document_links(entity_type, entity_id);

### 3. Document Versions
CREATE TABLE IF NOT EXISTS document_versions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER NOT NULL,
    version_number INTEGER NOT NULL DEFAULT 1,
    storage_key TEXT NOT NULL,
    change_summary TEXT,
    changed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    changed_by INTEGER
);

CREATE INDEX idx_docversions_document ON document_versions(document_id);
CREATE INDEX idx_docversions_version ON document_versions(version_number);