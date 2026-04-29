CREATE MATERIALIZED VIEW IF NOT EXISTS direcciones_autocomplete AS
SELECT
    v.cpine,
    v.cm,
    v.cv,
    p.nombre                                         AS provincia,
    m.nombre                                         AS municipio,
    v.tipo_via,
    v.nombre_via,
    (v.tipo_via || ' ' || v.nombre_via || ', ' ||
     m.nombre    || ', ' || p.nombre)               AS direccion_completa,
    immutable_unaccent(
        v.tipo_via || ' ' || v.nombre_via || ', ' ||
        m.nombre    || ', ' || p.nombre
    )                                                AS direccion_normalizada
FROM vias v
JOIN municipios m USING (cpine, cm)
JOIN provincias p USING (cpine);

CREATE UNIQUE INDEX IF NOT EXISTS idx_dac_pk
    ON direcciones_autocomplete (cpine, cm, cv);

CREATE INDEX IF NOT EXISTS idx_dac_trgm
    ON direcciones_autocomplete
    USING GIN (direccion_normalizada gin_trgm_ops);
