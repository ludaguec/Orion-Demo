-- Orion Semantic Database Schema
-- Unifies data from multiple enterprise sources into a coherent knowledge graph

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================================================
-- SEMANTIC ENTITIES - The unified vocabulary across all sources
-- ============================================================================

CREATE TABLE IF NOT EXISTS entities (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    entity_type VARCHAR(50) NOT NULL,  -- 'Customer', 'Region', 'Revenue', 'Pipeline', etc.
    name VARCHAR(255) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(entity_type, name),
    INDEX idx_entity_type (entity_type),
    INDEX idx_name (name)
);

-- ============================================================================
-- DATA SOURCE MAPPINGS - Link semantic entities to source system records
-- ============================================================================

CREATE TABLE IF NOT EXISTS source_mappings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    entity_id UUID NOT NULL,
    source_system VARCHAR(50) NOT NULL,  -- 'HubSpot', 'NetSuite', 'Salesforce', etc.
    source_record_id VARCHAR(255) NOT NULL,  -- ID in source system
    source_record_data JSONB,  -- Full record data from source
    last_synced TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (entity_id) REFERENCES entities(id),
    UNIQUE(source_system, source_record_id),
    INDEX idx_entity_id (entity_id),
    INDEX idx_source_system (source_system),
    INDEX idx_last_synced (last_synced)
);

-- ============================================================================
-- RELATIONSHIPS - Connect entities and define business logic
-- ============================================================================

CREATE TABLE IF NOT EXISTS relationships (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source_entity_id UUID NOT NULL,
    target_entity_id UUID NOT NULL,
    relationship_type VARCHAR(100) NOT NULL,  -- 'generates', 'contains', 'has', etc.
    weight DECIMAL(5,2) DEFAULT 1.0,  -- Strength of relationship (0-1)
    metadata JSONB,  -- Additional relationship metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (source_entity_id) REFERENCES entities(id),
    FOREIGN KEY (target_entity_id) REFERENCES entities(id),
    INDEX idx_source_entity (source_entity_id),
    INDEX idx_target_entity (target_entity_id),
    INDEX idx_relationship_type (relationship_type)
);

-- ============================================================================
-- METRICS & ATTRIBUTES - Quantifiable properties of entities
-- ============================================================================

CREATE TABLE IF NOT EXISTS metrics (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    entity_id UUID NOT NULL,
    metric_name VARCHAR(100) NOT NULL,  -- 'revenue', 'pipeline_value', 'customer_count', etc.
    metric_value DECIMAL(15,2),
    metric_date DATE,
    period_type VARCHAR(20) DEFAULT 'monthly',  -- 'daily', 'weekly', 'monthly', 'yearly'
    source_system VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (entity_id) REFERENCES entities(id),
    INDEX idx_entity_id (entity_id),
    INDEX idx_metric_name (metric_name),
    INDEX idx_metric_date (metric_date),
    INDEX idx_period_type (period_type)
);

-- ============================================================================
-- REASONING LOGS - Track all reasoning queries and results
-- ============================================================================

CREATE TABLE IF NOT EXISTS reasoning_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    query_text TEXT NOT NULL,
    query_type VARCHAR(50),  -- 'why', 'what', 'how', 'forecast', etc.
    answer TEXT,
    confidence_score DECIMAL(3,2),  -- 0.0 to 1.0
    sources_used JSONB,  -- Array of source systems used
    reasoning_path JSONB,  -- Step-by-step reasoning chain
    user_id VARCHAR(255),
    session_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_created_at (created_at),
    INDEX idx_user_id (user_id),
    INDEX idx_session_id (session_id)
);

-- ============================================================================
-- SEMANTIC GRAPH CACHE - Pre-computed relationships for fast querying
-- ============================================================================

CREATE TABLE IF NOT EXISTS semantic_graph_cache (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source_entity_id UUID NOT NULL,
    target_entity_id UUID NOT NULL,
    path_depth INT,
    path_length DECIMAL(5,2),
    path_description TEXT,
    cached_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,
    FOREIGN KEY (source_entity_id) REFERENCES entities(id),
    FOREIGN KEY (target_entity_id) REFERENCES entities(id),
    INDEX idx_source_entity (source_entity_id),
    INDEX idx_target_entity (target_entity_id),
    INDEX idx_cached_at (cached_at)
);

-- ============================================================================
-- SAMPLE DATA - Initialize semantic model
-- ============================================================================

-- Insert core entities
INSERT INTO entities (entity_type, name, description) VALUES
('Customer', 'Acme Corp', 'Enterprise customer - North America'),
('Customer', 'TechVision Inc', 'Mid-market customer - Europe'),
('Customer', 'Global Solutions', 'Enterprise customer - APAC'),
('Region', 'North America', 'NAM region'),
('Region', 'Europe', 'EMEA region'),
('Region', 'APAC', 'Asia Pacific region'),
('Metric', 'Revenue', 'Total recognized revenue'),
('Metric', 'Pipeline', 'Sales pipeline value'),
('Status', 'Active', 'Account is active'),
('Status', 'At Risk', 'Account has churn risk')
ON CONFLICT (entity_type, name) DO NOTHING;

-- Insert key relationships
INSERT INTO relationships (source_entity_id, target_entity_id, relationship_type, weight) VALUES
(
    (SELECT id FROM entities WHERE entity_type = 'Customer' AND name = 'Acme Corp'),
    (SELECT id FROM entities WHERE entity_type = 'Region' AND name = 'North America'),
    'operates_in',
    1.0
),
(
    (SELECT id FROM entities WHERE entity_type = 'Customer' AND name = 'TechVision Inc'),
    (SELECT id FROM entities WHERE entity_type = 'Region' AND name = 'Europe'),
    'operates_in',
    1.0
),
(
    (SELECT id FROM entities WHERE entity_type = 'Region' AND name = 'Europe'),
    (SELECT id FROM entities WHERE entity_type = 'Metric' AND name = 'Revenue'),
    'generates',
    0.8
)
ON CONFLICT DO NOTHING;

-- ============================================================================
-- INDEXES FOR PERFORMANCE
-- ============================================================================

CREATE INDEX IF NOT EXISTS idx_entities_type_name ON entities(entity_type, name);
CREATE INDEX IF NOT EXISTS idx_source_mappings_entity ON source_mappings(entity_id, source_system);
CREATE INDEX IF NOT EXISTS idx_relationships_path ON relationships(source_entity_id, target_entity_id);
CREATE INDEX IF NOT EXISTS idx_metrics_entity_date ON metrics(entity_id, metric_date DESC);
