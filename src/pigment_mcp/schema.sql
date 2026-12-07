-- MCP-2
CREATE TABLE IF NOT EXISTS paints (
    id          TEXT PRIMARY KEY,         -- e.g. "sampleco-forest-green"  (brand-slug + name-slug)
    brand       TEXT NOT NULL,
    range_name  TEXT,                     -- "Base", "Layer", "Contrast", ...
    name        TEXT NOT NULL,
    hex         TEXT NOT NULL CHECK (length(hex) = 7),
    finish      TEXT,                     -- matte / satin / metallic / wash
    -- TODO: precompute Lab so matching doesn't redo conversions on every query
    lab_l       REAL, lab_a REAL, lab_b REAL
);

CREATE TABLE IF NOT EXISTS inventory (
    paint_id    TEXT PRIMARY KEY REFERENCES paints(id),
    quantity    INTEGER NOT NULL DEFAULT 1 CHECK (quantity >= 0),
    status      TEXT NOT NULL DEFAULT 'full' CHECK (status IN ('full', 'low', 'empty')),
    updated_at  TEXT NOT NULL DEFAULT (datetime('now'))
);

-- TODO(MCP-2): index on (brand, name) for search
