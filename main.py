from src.api.opensky_api import AeroplanesAPI
from src.models.aeroplane import Aeroplane
from src.storage.json_saver import JSONSaver
from src.utils.exceptions import ServiceUnavailableError


def user_interaction() -> None:
    # Инициализируем компоненты
    api = AeroplanesAPI()
    saver = JSONSaver()

    print("--- Мониторинг воздушного пространства ---")
    country = input("Введите страну на английском (например, France): ").strip()

    if not country:
        print("Название страны не может быть пустым.")
        return

    # 1. Получаем координаты (может вернуть None, если страна не найдена)
    coords = api.get_coordinates(country)

    if not coords:
        print(f"Не удалось найти координаты для страны: {country}")
        return

    try:
        # Пытаемся получить актуальные данные из API
        print(f"Запрашиваю данные для {country}...")
        raw_flights = api.get_aeroplanes(coords)
        planes = Aeroplane.cast_to_object_list(raw_flights)

        # Если данные получены, очищаем старый файл (опционально) или просто работаем
        print("Данные успешно получены из сети.")

    except ServiceUnavailableError as e:
        # КЭШИРОВАНИЕ: Если API недоступно, берем данные из JSON
        print(f"\n[!] {e}")
        print("Загружаю последние сохраненные данные из кэша...")

        cached_data = saver._load()
        # Превращаем словари из JSON обратно в объекты Aeroplane
        planes = [Aeroplane(**p) for p in cached_data]

        # Фильтруем кэш, чтобы показать самолеты только нужной страны (если они там есть)
        planes = [p for p in planes if p.country.lower() == country.lower()]

    if not planes:
        print(f"Нет данных о полетах над {country} ни в сети, ни в кэше.")
        return

    # 2. Сортировка (использует магические методы __lt__ / __gt__)
    planes.sort(reverse=True)

    # 3. Вывод ТОП-5 и сохранение в кэш
    top_n = 5
    print(f"\nТОП-{top_n} самолетов по высоте над {country}:")
    print("-" * 50)

    for p in planes[:top_n]:
        print(p)  # Использует __str__
        # Сохраняем в файл только свежие данные, полученные из API
        # (если мы в офлайне, добавлять их снова в тот же файл нет смысла)
        if 'raw_flights' in locals():
            saver.add(p)
    print("-" * 50)


if __name__ == "__main__":
    user_interaction()
