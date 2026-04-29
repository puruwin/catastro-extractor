-- unaccent() es STABLE, no IMMUTABLE, lo que impide usarla en expresiones de índice.
-- La versión de dos argumentos unaccent(regdictionary, text) sí es IMMUTABLE.
CREATE OR REPLACE FUNCTION immutable_unaccent(text)
RETURNS text
LANGUAGE plpgsql IMMUTABLE STRICT PARALLEL SAFE
AS $$
BEGIN
    RETURN unaccent($1);
END;
$$;

CREATE TABLE IF NOT EXISTS provincias (
    cpine      TEXT PRIMARY KEY,
    nombre     TEXT NOT NULL,
    raw        JSONB,
    scraped_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS municipios (
    cpine      TEXT NOT NULL,
    cm         TEXT NOT NULL,
    cd         TEXT NOT NULL,
    cmc        TEXT NOT NULL,
    nombre     TEXT NOT NULL,
    carto      TEXT,
    raw        JSONB,
    scraped_at TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (cpine, cm),
    FOREIGN KEY (cpine) REFERENCES provincias(cpine)
);

CREATE TABLE IF NOT EXISTS vias (
    cpine      TEXT NOT NULL,
    cm         TEXT NOT NULL,
    cv         TEXT NOT NULL,
    tipo_via   TEXT NOT NULL,
    nombre_via TEXT NOT NULL,
    ine_ecine  TEXT,
    ine_esine  TEXT,
    ine_nucine TEXT,
    ine_vine   TEXT,
    ine_sine   TEXT,
    ine_deine  TEXT,
    raw        JSONB,
    scraped_at TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (cpine, cm, cv),
    FOREIGN KEY (cpine, cm) REFERENCES municipios(cpine, cm)
);

CREATE TABLE IF NOT EXISTS scrape_checkpoints (
    phase        TEXT NOT NULL,
    key          TEXT NOT NULL,
    status       TEXT NOT NULL DEFAULT 'done',
    error_msg    TEXT,
    completed_at TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (phase, key)
);
