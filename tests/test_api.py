from unittest.mock import patch

import pytest
import requests

from src.api.opensky_api import AeroplanesAPI
from src.utils.exceptions import ServiceUnavailableError


@patch('requests.get')
def test_get_coordinates_success(mock_get):
    """Проверка парсинга координат, если API ответило успешно."""
    # Имитируем ответ от Nominatim
    mock_get.return_value.json.return_value = [{'boundingbox': ['10', '20', '30', '40']}]

    api = AeroplanesAPI()
    coords = api.get_coordinates("Russia")

    assert coords == ['10', '20', '30', '40']
    assert mock_get.called


@patch('requests.get')
def test_get_aeroplanes_connection_error(mock_get):
    """Проверка, что при ошибке сети выбрасывается ServiceUnavailableError."""
    mock_get.side_effect = requests.exceptions.ConnectionError

    api = AeroplanesAPI()

    with pytest.raises(ServiceUnavailableError) as excinfo:
        api.get_aeroplanes(['10', '20', '30', '40'])

    assert "Сервер OpenSky недоступен" in str(excinfo.value)
