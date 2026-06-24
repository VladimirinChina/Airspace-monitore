class Aeroplane:
    """
    Класс, представляющий объект самолета.

    Атрибуты:
        callsign (str): Позывной рейса.
        country (str): Страна происхождения или регистрации.
        velocity (float): Скорость самолета в м/с.
        altitude (float): Барометрическая высота в метрах.
    """

    def __init__(self, callsign: str, country: str, velocity: float, altitude: float) -> None:
        """
        Инициализирует экземпляр самолета с валидацией входных данных.
        """
        self.callsign = (callsign or "N/A").strip()
        self.country = country
        self.velocity = velocity or 0.0
        self.altitude = altitude or 0.0

    def __repr__(self) -> str:
        """Возвращает строковое представление объекта для отладки."""
        return f"Aeroplane('{self.callsign}', {self.altitude}m)"

    def __gt__(self, other: "Aeroplane") -> bool:
        """Определяет логику сравнения 'больше' по высоте полета."""
        return self.altitude > other.altitude

    def __lt__(self, other: "Aeroplane") -> bool:
        """Определяет логику сравнения 'меньше' по высоте полета."""
        return self.altitude < other.altitude

    @staticmethod
    def cast_to_object_list(raw_data: list) -> list:
        """
        Преобразует список кортежей (данных из API) в список объектов Aeroplane.

        Args:
            raw_data (list): Список списков, где каждый подсписок — данные одного самолета.

        Returns:
            list: Список экземпляров класса Aeroplane.
        """
        if not raw_data:
            return []
        return [Aeroplane(p[1], p[2], p[9], p[7]) for p in raw_data]
