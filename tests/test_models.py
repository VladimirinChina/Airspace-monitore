from src.models.aeroplane import Aeroplane


def test_aeroplane_creation():
    """Проверка инициализации и валидации данных."""
    plane = Aeroplane("AFR123", "France", 250.5, 10000)
    assert plane.callsign == "AFR123"
    assert plane.altitude == 10000

    # Проверка обработки пустых данных (None)
    plane_none = Aeroplane(None, "Italy", None, None)
    assert plane_none.callsign == "N/A"
    assert plane_none.velocity == 0.0


def test_aeroplane_comparison():
    """Проверка работы магических методов __gt__ и __lt__ (сравнение по высоте)."""
    plane_low = Aeroplane("LOW", "Germany", 200, 5000)
    plane_high = Aeroplane("HIGH", "Germany", 200, 12000)

    assert plane_high > plane_low
    assert plane_low < plane_high
