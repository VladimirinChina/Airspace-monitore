from abc import ABC, abstractmethod


class BaseAPI(ABC):
    """
    Абстрактный класс для работы с внешними API.
    Определяет обязательный интерфейс для всех наследников.
    """

    @abstractmethod
    def get_coordinates(self, country_name: str) -> list:
        """
        Метод для получения географических координат страны.
        """
        pass

    @abstractmethod
    def get_aeroplanes(self, coords: list) -> list:
        """
        Метод для получения данных о самолетах в заданных координатах.
        """
        pass
