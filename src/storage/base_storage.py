from abc import ABC, abstractmethod
from typing import Any


class BaseStorage(ABC):
    """
    Абстрактный класс для систем хранения данных.
    """

    @abstractmethod
    def add(self, aeroplane: Any) -> None:
        """
        Метод для добавления данных в хранилище.
        """
        pass

    @abstractmethod
    def _load(self) -> list:
        """
        Метод для загрузки данных из хранилища.
        """
        pass
