CREATE INDEX IF NOT EXISTS idx_municipios_nombre_trgm
    ON municipios USING GIN (immutable_unaccent(nombre) gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_vias_nombre_trgm
    ON vias USING GIN (immutable_unaccent(nombre_via) gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_vias_muni
    ON vias (cpine, cm);

CREATE INDEX IF NOT EXISTS idx_checkpoints_phase_status
    ON scrape_checkpoints (phase, status);
