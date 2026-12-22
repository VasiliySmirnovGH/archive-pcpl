from dataclasses import dataclass


@dataclass(frozen=True)
class Supplier:
    id: int
    name: str


@dataclass(frozen=True)
class Part:
    id: int
    name: str
    price: int  # рубли за единицу
    supplier_id: int  # основной поставщик


@dataclass(frozen=True)
class Supply:
    supplier_id: int
    part_id: int
