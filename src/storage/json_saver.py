import json
import os
from typing import Any, List

from src.storage.base_storage import BaseStorage


class JSONSaver(BaseStorage):  # Убрали ABC, так как это уже конечная реализация
    """
    Класс для сохранения и управления данными о самолетах в формате JSON.
    """

    def __init__(self, filename: str = "flights.json") -> None:
        """
        Инициализирует путь к файлу и создает необходимые директории.
        """
        self.path = os.path.join("data", filename)
        os.makedirs("data", exist_ok=True)

    def add(self, aeroplane: Any) -> None:
        """
        Сохраняет объект самолета в JSON-файл.
        """
        plane_dict = aeroplane.__dict__ if hasattr(aeroplane, '__dict__') else aeroplane
        data = self._load()
        data.append(plane_dict)
        self._save(data)

    def _save(self, data: List[dict]) -> None:
        """
        Внутренний метод для записи данных в файл.
        """
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def _load(self) -> List[Any]:
        """
        Приватный метод для чтения данных из файла.
        """
        if not os.path.exists(self.path):
            return []

        with open(self.path, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                # Проверка для mypy: убеждаемся, что из файла пришел именно список
                return data if isinstance(data, list) else []
            except json.JSONDecodeError:
                return []
