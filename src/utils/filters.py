from typing import List, Optional, Tuple

from src.models.aeroplane import Aeroplane


def filter_by_country(
    planes: List[Aeroplane], countries: List[str]
) -> List[Aeroplane]:
    """Фильтрация по стране регистрации."""
    if not countries:
        return planes

    countries_lower = [c.lower() for c in countries]

    return [
        plane
        for plane in planes
        if plane.country.lower() in countries_lower
    ]


def parse_altitude_range(range_str: str) -> Optional[Tuple[float, float]]:
    """Парсинг диапазона высот: '1000 - 5000'."""
    if not range_str:
        return None

    try:
        parts = range_str.replace(" ", "").split("-")
        if len(parts) != 2:
            return None

        min_alt = float(parts[0])
        max_alt = float(parts[1])

        return min_alt, max_alt
    except ValueError:
        return None


def filter_by_altitude(
    planes: List[Aeroplane],
    altitude_range: Optional[Tuple[float, float]],
) -> List[Aeroplane]:
    """Фильтрация по диапазону высоты."""
    if not altitude_range:
        return planes

    min_alt, max_alt = altitude_range

    return [
        plane
        for plane in planes
        if min_alt <= plane.altitude <= max_alt
    ]


def sort_by_altitude(planes: list) -> list:
    """
    Сортирует список самолетов по высоте (по убыванию).

    Благодаря магическому методу __lt__ в классе Aeroplane,
    мы можем использовать встроенную функцию sorted().
    """
    return sorted(planes, reverse=True)


def filter_by_velocity(planes: list, min_speed: float) -> list:
    """
    Фильтрует самолеты, скорость которых выше заданной.
    """
    return [p for p in planes if p.velocity > min_speed]


def get_top_n(planes: list, n: int) -> list:
    """
    Возвращает первые N элементов из списка.
    """
    return planes[:n]
