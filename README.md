# catastro-extractor

Scraper del callejero público de la [Sede Electrónica del Catastro](https://www.catastro.hacienda.gob.es/) español. Descarga la jerarquía completa de direcciones (provincias → municipios → vías → números) y la almacena en PostgreSQL con índices optimizados para autocompletado y normalización de direcciones.

---

## Requisitos

- Python 3.11 o superior
- PostgreSQL 14 o superior
- Las extensiones `unaccent` y `pg_trgm` (incluidas en PostgreSQL por defecto, se instalan automáticamente)

---

## Instalación

```bash
# 1. Clonar el repositorio
git clone <url-del-repo>
cd catastro-extractor

# 2. Crear el entorno virtual
python -m venv .venv

# 3. Activar el entorno virtual
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 4. Instalar el proyecto
pip install -e .
```

---

## Configuración

Copia el fichero de ejemplo y edítalo con tus credenciales:

```bash
cp .env.example .env
```

Variables disponibles en `.env`:

| Variable | Descripción | Valor por defecto |
|---|---|---|
| `DATABASE_URL` | Cadena de conexión PostgreSQL | `postgresql://catastro:secret@localhost:5432/catastro_db` |
| `MAX_CONCURRENCY` | Peticiones HTTP simultáneas máximas | `3` |
| `MAX_REQUESTS_PER_SECOND` | Tasa máxima de peticiones por segundo a la API | `0.5` |
| `COOLDOWN_SECONDS` | Pausa global (segundos) al recibir un 403 de la API | `3600.0` |
| `REQUEST_TIMEOUT` | Timeout por petición en segundos | `30.0` |
| `MAX_RETRIES` | Reintentos ante errores transitorios | `5` |
| `LOG_LEVEL` | Nivel de log (`DEBUG`, `INFO`, `WARNING`) | `INFO` |

---

## Base de datos

Crea el usuario y la base de datos en PostgreSQL antes de continuar:

```sql
CREATE USER catastro_admin WITH PASSWORD 'tu_password';
CREATE DATABASE catastro_db OWNER catastro_admin;
GRANT ALL PRIVILEGES ON DATABASE catastro_db TO catastro_admin;
```

Luego inicializa el esquema (tablas, índices y vista de autocompletado):

```bash
catastro-extractor init-db
```

---

## Uso

### Ejecutar todas las fases (recomendado)

```bash
catastro-extractor scrape all
```

Esto ejecuta las fases 1, 2 y 3 secuencialmente. La fase 4 (números de portal) está desactivada por defecto.

### Ejecutar fases por separado

```bash
catastro-extractor scrape provinces   # Fase 1: 52 provincias (~1 segundo)
catastro-extractor scrape municipios  # Fase 2: ~8.100 municipios (~1 minuto)
catastro-extractor scrape vias        # Fase 3: ~1.100.000 vías (~2-4 horas)
catastro-extractor scrape inspire     # Fase 4: parcelas catastrales INSPIRE (~2-8 horas)
```

### Ajustar concurrencia

```bash
# Más conservador para evitar problemas con el servidor del Catastro
catastro-extractor scrape vias --concurrency 3
```

---

## Fases de scraping

| Fase | Comando | Registros aprox. | Tiempo estimado | Fuente |
|---|---|---|---|---|
| 1 - Provincias | `scrape provinces` | 52 | < 1 segundo | API Catastro |
| 2 - Municipios | `scrape municipios` | ~8.100 | ~1 minuto | API Catastro |
| 3 - Vías | `scrape vias` | ~1.100.000 | 2-4 horas | API Catastro |
| 4 - Parcelas | `scrape inspire` | ~40 millones | 2-8 horas | INSPIRE GML |

El scraping es **reanudable**: si se interrumpe, al volver a ejecutar el mismo comando solo procesa lo que falta gracias a la tabla `scrape_checkpoints`.

---

## Esquema de la base de datos

```
provincias          → cpine (PK), nombre
municipios          → cpine + cm (PK), nombre, códigos DGC e INE
vias                → cpine + cm + cv (PK), tipo_via, nombre_via, códigos INE
numeros             → cpine + cm + cv + numero + letra (PK), pc1 + pc2 (ref. catastral)
parcelas            → rc (PK, 14 chars), area_m2
scrape_checkpoints  → control de progreso por fase
```

### Relación entre tablas

Las tablas `numeros` y `parcelas` se pueden cruzar por referencia catastral:

```sql
SELECT n.cpine, n.cm, n.cv, n.numero, p.area_m2
FROM numeros n
JOIN parcelas p ON p.rc = n.pc1 || n.pc2;
```

`numeros.pc1 || numeros.pc2` forma la referencia catastral de 14 caracteres que identifica la parcela (finca) a la que pertenece cada número de portal.

### Vista de autocompletado

Tras el scraping, refresca la vista materializada que combina toda la jerarquía en un campo de texto indexado con trigramas:

```bash
psql $DATABASE_URL -c "REFRESH MATERIALIZED VIEW CONCURRENTLY direcciones_autocomplete;"
```

### Consultar el autocompletado

```sql
SELECT direccion_completa
FROM direcciones_autocomplete
WHERE direccion_normalizada % unaccent('gran via madrid')
ORDER BY similarity(direccion_normalizada, unaccent('gran via madrid')) DESC
LIMIT 10;
```

El operador `%` usa el índice GIN de trigramas y devuelve coincidencias aproximadas independientemente de acentos o mayúsculas.

---

## Recomendaciones para evitar bloqueos de IP

La API del Catastro es pública y no requiere autenticación, pero conviene ser respetuoso:

- **Usa `--concurrency 5`** para las fases largas (vías y números).
- **Ejecuta en horario de baja carga**: madrugada o fin de semana.
- **Evita IPs de nube pública** (AWS, Azure, GCP): los servicios del gobierno español a veces bloquean rangos de datacenters. Desde una IP residencial o de empresa no hay problema.
- El reintento automático con backoff exponencial ya está configurado: ante un error 429 o 5xx, el script espera entre 1 y 60 segundos antes de reintentar.

---

## Tamaño estimado de la base de datos

| Componente | Tamaño estimado |
|---|---|
| Provincias + municipios | < 10 MB |
| Vías (datos + índices GIN) | ~1-2 GB |
| Vista `direcciones_autocomplete` + índice | ~600 MB |
| **Total fases 1-3** | **~2 GB** |
| Parcelas INSPIRE (fase 4) | ~3-5 GB |

---

## Fuentes de datos

### API del Callejero (fases 1-4)

Servicios web libres de la Sede Electrónica del Catastro (versión 2.6). No requieren registro ni autenticación.

- **Callejero por nombre**: `https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/json/`
- **Callejero por códigos**: `https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejeroCodigos.svc/json/`

Límite estimado: ~4.800 peticiones/hora. El cliente incorpora rate limiting (0,5 req/s) y cooldown automático de 1 hora al recibir un 403.

### INSPIRE GML (fase 5)

Ficheros de descarga predefinidos por municipio, actualizados dos veces al año. Sin límite de peticiones (ficheros estáticos).

- **Atom feed de parcelas**: `https://www.catastro.hacienda.gob.es/INSPIRE/CadastralParcels/ES.SDGC.CP.atom.xml`
- **Atom feed de direcciones**: `https://www.catastro.hacienda.gob.es/INSPIRE/Addresses/ES.SDGC.AD.atom.xml`
- **Atom feed de edificios**: `https://www.catastro.hacienda.gob.es/INSPIRE/buildings/ES.SDGC.BU.atom.xml`

Actualmente solo se descarga el feed de parcelas (CP). Direcciones y edificios están disponibles para futuras fases.

### Consulta por referencia catastral (no implementado, para uso bajo demanda)

El endpoint `Consulta_DNPRC` permite obtener en una sola petición todos los datos no protegidos de un inmueble a partir de su referencia catastral: dirección completa, uso, superficie, antigüedad y unidades constructivas. Indicado para autocompletar formularios cuando el usuario introduce una RC manualmente.

```
GET https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/json/Consulta_DNPRC?RefCat={rc}
```
