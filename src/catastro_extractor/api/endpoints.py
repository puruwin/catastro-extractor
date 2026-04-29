from catastro_extractor.api.client import BASE_CALLEJERO, CatastroClient
from catastro_extractor.api.parsers import _normalize_list


async def get_provincias(client: CatastroClient) -> list[dict]:
    data = await client.get(BASE_CALLEJERO, "ObtenerProvincias", {})
    raw = (
        data.get("consulta_provincieroResult", {})
        .get("provinciero", {})
        .get("prov", [])
    )
    return _normalize_list(raw)


async def get_municipios(client: CatastroClient, provincia: str) -> list[dict]:
    data = await client.get(
        BASE_CALLEJERO,
        "ObtenerMunicipios",
        {"Provincia": provincia},
    )
    raw = (
        data.get("consulta_municipieroResult", {})
        .get("municipiero", {})
        .get("muni", [])
    )
    return _normalize_list(raw)


async def get_vias(client: CatastroClient, provincia: str, municipio: str) -> list[dict]:
    data = await client.get(
        BASE_CALLEJERO,
        "ObtenerCallejero",
        {"Provincia": provincia, "Municipio": municipio},
    )
    raw = (
        data.get("consulta_callejeroResult", {})
        .get("callejero", {})
        .get("calle", [])
    )
    return _normalize_list(raw)


