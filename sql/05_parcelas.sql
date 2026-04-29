-- Parcelas catastrales descargadas desde el servicio INSPIRE del Catastro.
-- rc = referencia catastral de 14 chars (nivel finca/parcela).
-- Joinable con numeros via: numeros.pc1 || numeros.pc2 = parcelas.rc
CREATE TABLE IF NOT EXISTS parcelas (
    rc         TEXT PRIMARY KEY,
    area_m2    NUMERIC,
    scraped_at TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_parcelas_rc ON parcelas (rc);
