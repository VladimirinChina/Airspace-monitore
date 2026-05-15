import pytest

from src.models.aeroplane import Aeroplane
from src.utils.filters import (filter_by_altitude, filter_by_country, filter_by_velocity, parse_altitude_range,
                               sort_by_altitude)


@pytest.fixture
def sample_planes():
    """Фикстура с тестовыми данными самолетов."""
    return [
        Aeroplane(callsign="PLN1", altitude=10000, velocity=200, country="France"),
        Aeroplane(callsign="PLN2", altitude=5000, velocity=150, country="Germany"),
        Aeroplane(callsign="PLN3", altitude=2000, velocity=100, country="France"),
    ]


def test_filter_by_country(sample_planes):
    """Тест фильтрации по списку стран."""
    # Передаем списком, как требует функция
    result = filter_by_country(sample_planes, ["France"])
    assert len(result) == 2
    assert all(p.country == "France" for p in result)


def test_parse_altitude_range():
    """Тест парсинга строки диапазона высот."""
    assert parse_altitude_range("1000 - 5000") == (1000.0, 5000.0)
    assert parse_altitude_range("invalid") is None


def test_filter_by_altitude(sample_planes):
    """Тест фильтрации по диапазону (min, max)."""
    range_val = (3000, 11000)
    result = filter_by_altitude(sample_planes, range_val)
    # Должны остаться PLN1 (10000) и PLN2 (5000)
    assert len(result) == 2
    assert "PLN3" not in [p.callsign for p in result]


def test_filter_by_velocity(sample_planes):
    """Тест фильтрации по скорости (используем правильное имя функции)."""
    result = filter_by_velocity(sample_planes, 120)
    assert len(result) == 2
    assert result[0].velocity > 120


def test_sort_by_altitude(sample_planes):
    """Тест сортировки по высоте."""
    sorted_planes = sort_by_altitude(sample_planes)
    assert sorted_planes[0].altitude == 10000
    assert sorted_planes[-1].altitude == 2000
