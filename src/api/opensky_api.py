import requests

from src.api.base_api import BaseAPI
from src.utils.exceptions import ServiceUnavailableError


class AeroplanesAPI(BaseAPI):
    """
    Класс для взаимодействия с внешними API (Nominatim и OpenSky).
    Реализует методы получения географических зон и данных о рейсах.
    """

    def get_coordinates(self, country_name: str) -> list:
        """
        Получает географические границы (boundingbox) страны.
        """
        url = f"https://nominatim.openstreetmap.org/search?country={country_name}&format=json"
        response = requests.get(url, headers={'User-Agent': 'FlightCourseWork'})
        data = response.json()

        if not isinstance(data, list) or not data:
            return []

        # Мы явно берем результат и гарантируем, что это список
        result = data[0].get('boundingbox')
        return result if isinstance(result, list) else []

    def get_aeroplanes(self, bbox: list) -> list:
        """
        Запрашивает данные о полетах.
        """
        if not bbox:
            return []

        params = {
            'lamin': bbox[0], 'lamax': bbox[1],
            'lomin': bbox[2], 'lomax': bbox[3]
        }
        url = "https://opensky-network.org/api/states/all"

        try:
            res = requests.get(url, params=params, timeout=5)
            res.raise_for_status()
            # Добавляем проверку isinstance, чтобы mypy видел: мы возвращаем именно list
            states = res.json().get('states')
            return states if isinstance(states, list) else []

        except (requests.exceptions.RequestException, requests.exceptions.ConnectionError):
            raise ServiceUnavailableError("Сервер OpenSky недоступен. Переходим в офлайн-режим.") from None
