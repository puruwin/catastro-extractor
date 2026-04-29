from dataclasses import dataclass, field


@dataclass
class Provincia:
    cpine: str
    nombre: str
    raw: dict = field(default_factory=dict)


@dataclass
class Municipio:
    cpine: str
    cm: str
    cd: str
    cmc: str
    nombre: str
    carto: str | None = None
    raw: dict = field(default_factory=dict)


@dataclass
class Via:
    cpine: str
    cm: str
    cv: str
    tipo_via: str
    nombre_via: str
    ine_ecine: str | None = None
    ine_esine: str | None = None
    ine_nucine: str | None = None
    ine_vine: str | None = None
    ine_sine: str | None = None
    ine_deine: str | None = None
    raw: dict = field(default_factory=dict)


@dataclass
class Parcela:
    rc: str
    area_m2: float | None = None
