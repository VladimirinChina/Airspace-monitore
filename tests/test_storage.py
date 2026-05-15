from src.models.aeroplane import Aeroplane
from src.storage.json_saver import JSONSaver


def test_json_saver_add_and_load(tmp_path):
    """Тестируем сохранение в файл, используя временную папку."""
    # Создаем тестовый файл во временной директории
    test_file = tmp_path / "test_flights.json"
    saver = JSONSaver(filename=str(test_file))

    plane = Aeroplane("TEST1", "Mars", 100, 500)
    saver.add(plane)

    loaded_data = saver._load()
    assert len(loaded_data) == 1
    assert loaded_data[0]['callsign'] == "TEST1"
