from catastro_extractor.db.models import Municipio, Provincia, Via


def parse_provincia(raw: dict) -> Provincia:
    return Provincia(cpine=raw["cpine"], nombre=raw["np"], raw=raw)


def parse_municipio(raw: dict, cpine: str) -> Municipio:
    loine = raw.get("loine", {})
    locat = raw.get("locat", {})
    return Municipio(
        cpine=cpine,
        cm=str(loine.get("cm", "")),
        cd=str(locat.get("cd", "")),
        cmc=str(locat.get("cmc", "")),
        nombre=raw.get("nm", ""),
        carto=raw.get("carto"),
        raw=raw,
    )


def parse_via(raw: dict, cpine: str, cm: str) -> Via:
    dirine = raw.get("dirine") or {}
    dir_ = raw.get("dir", {})
    return Via(
        cpine=cpine,
        cm=cm,
        cv=str(dir_.get("cv", "")),
        tipo_via=str(dir_.get("tv", "")),
        nombre_via=str(dir_.get("nv", "")),
        ine_ecine=_str_or_none(dirine.get("ecine")),
        ine_esine=_str_or_none(dirine.get("esine")),
        ine_nucine=_str_or_none(dirine.get("nucine")),
        ine_vine=_str_or_none(dirine.get("vine")),
        ine_sine=_str_or_none(dirine.get("sine")),
        ine_deine=_str_or_none(dirine.get("deine")),
        raw=raw,
    )


def _normalize_list(value: object) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _str_or_none(value: object) -> str | None:
    if value is None or value == "":
        return None
    return str(value)
