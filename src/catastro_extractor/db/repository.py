import json

import psycopg

from catastro_extractor.db.models import Municipio, Parcela, Provincia, Via


async def upsert_provincia(conn: psycopg.AsyncConnection, p: Provincia) -> None:
    await conn.execute(
        """
        INSERT INTO provincias (cpine, nombre, raw)
        VALUES (%s, %s, %s)
        ON CONFLICT (cpine) DO UPDATE
        SET nombre = EXCLUDED.nombre, raw = EXCLUDED.raw, scraped_at = now()
        """,
        (p.cpine, p.nombre, json.dumps(p.raw)),
    )


async def upsert_municipio(conn: psycopg.AsyncConnection, m: Municipio) -> None:
    await conn.execute(
        """
        INSERT INTO municipios (cpine, cm, cd, cmc, nombre, carto, raw)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (cpine, cm) DO UPDATE
        SET cd = EXCLUDED.cd, cmc = EXCLUDED.cmc, nombre = EXCLUDED.nombre,
            carto = EXCLUDED.carto, raw = EXCLUDED.raw, scraped_at = now()
        """,
        (m.cpine, m.cm, m.cd, m.cmc, m.nombre, m.carto, json.dumps(m.raw)),
    )


async def upsert_via(conn: psycopg.AsyncConnection, v: Via) -> None:
    await conn.execute(
        """
        INSERT INTO vias (cpine, cm, cv, tipo_via, nombre_via,
                          ine_ecine, ine_esine, ine_nucine, ine_vine, ine_sine, ine_deine, raw)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (cpine, cm, cv) DO UPDATE
        SET tipo_via = EXCLUDED.tipo_via, nombre_via = EXCLUDED.nombre_via,
            ine_ecine = EXCLUDED.ine_ecine, ine_esine = EXCLUDED.ine_esine,
            ine_nucine = EXCLUDED.ine_nucine, ine_vine = EXCLUDED.ine_vine,
            ine_sine = EXCLUDED.ine_sine, ine_deine = EXCLUDED.ine_deine,
            raw = EXCLUDED.raw, scraped_at = now()
        """,
        (
            v.cpine, v.cm, v.cv, v.tipo_via, v.nombre_via,
            v.ine_ecine, v.ine_esine, v.ine_nucine,
            v.ine_vine, v.ine_sine, v.ine_deine,
            json.dumps(v.raw),
        ),
    )


async def upsert_parcela(conn: psycopg.AsyncConnection, p: Parcela) -> None:
    await conn.execute(
        """
        INSERT INTO parcelas (rc, area_m2)
        VALUES (%s, %s)
        ON CONFLICT (rc) DO UPDATE
        SET area_m2 = EXCLUDED.area_m2, scraped_at = now()
        """,
        (p.rc, p.area_m2),
    )


async def get_done_inspire_keys(conn: psycopg.AsyncConnection) -> set[str]:
    rows = await conn.execute(
        "SELECT key FROM scrape_checkpoints WHERE phase = 'inspire' AND status = 'done'"
    )
    return {r[0] async for r in rows}


async def mark_done(conn: psycopg.AsyncConnection, phase: str, key: str) -> None:
    await conn.execute(
        """
        INSERT INTO scrape_checkpoints (phase, key, status)
        VALUES (%s, %s, 'done')
        ON CONFLICT (phase, key) DO UPDATE SET status = 'done', error_msg = NULL,
            completed_at = now()
        """,
        (phase, key),
    )


async def mark_error(
    conn: psycopg.AsyncConnection, phase: str, key: str, error: str
) -> None:
    await conn.execute(
        """
        INSERT INTO scrape_checkpoints (phase, key, status, error_msg)
        VALUES (%s, %s, 'error', %s)
        ON CONFLICT (phase, key) DO UPDATE SET status = 'error',
            error_msg = EXCLUDED.error_msg, completed_at = now()
        """,
        (phase, key, error),
    )


async def is_done(conn: psycopg.AsyncConnection, phase: str, key: str) -> bool:
    row = await conn.fetchrow(
        "SELECT 1 FROM scrape_checkpoints WHERE phase = %s AND key = %s AND status = 'done'",
        (phase, key),
    )
    return row is not None


async def get_pending_municipios(
    conn: psycopg.AsyncConnection,
) -> list[tuple[str, str, str, str]]:
    """Return (cpine, cm, provincia_nombre, municipio_nombre) not yet scraped for vias."""
    rows = await conn.execute(
        """
        SELECT m.cpine, m.cm, p.nombre, m.nombre
        FROM municipios m
        JOIN provincias p USING (cpine)
        WHERE NOT EXISTS (
            SELECT 1 FROM scrape_checkpoints sc
            WHERE sc.phase = 'vias' AND sc.key = m.cpine || ':' || m.cm
              AND sc.status = 'done'
        )
        ORDER BY m.cpine, m.cm
        """
    )
    return [(r[0], r[1], r[2], r[3]) async for r in rows]


