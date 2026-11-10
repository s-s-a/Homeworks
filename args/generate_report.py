import datetime


def generate_report(report_name, *data_rows, **report_settings):
    """
    Формирует и выводит текстовый отчет на основе переданных данных.
    """
    if report_settings.get("include_timestamp") is True:
        print(f"[{datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}]")

    print("--- ОТЧЕТ ---")
    print(f"Название: {report_name}")
    print("-" * 13)

    if report_settings:
        print("Настройки отчета:")
        for key, value in report_settings.items():
            print(f"  - {key}: {value}")
        print("-" * 13)

    print("Данные:")
    if not data_rows:
        print("  (пусто)")
    else:
        for i, row in enumerate(data_rows, 1):
            print(f"  {i}. {row}")

    print("--- КОНЕЦ ОТЧЕТА ---\n")


# Примеры использования
generate_report("Ежедневные продажи", ("Товар А", 10, 500), ("Товар Б", 5, 1200), author="Алексей", include_timestamp=True)

generate_report("Список пользователей", ("user1", "active"), ("user2", "inactive"))
