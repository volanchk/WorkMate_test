import argparse
import sys
from pathlib import Path
from .reports import generate_report
from .utils import read_csv_files


def create_parser():
    """Создание парсера аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Анализ эффективности работы разработчиков",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV файлам с данными (можно указать несколько)",
    )

    parser.add_argument(
        "--report",
        choices=[
            "performance",
            "team_performance",
        ],  # Здесь можно добавить требуемые отчеты.
        default="performance",
        help="Тип отчета (performance - средняя эффективность по позициям)",
    )

    return parser


def validate_files(file_paths):
    """Проверка существования файлов."""

    for file_path in file_paths:
        path = Path(file_path)

        if not path.exists():
            print(f"Ошибка: файл '{file_path}' не найден", file=sys.stderr)
            sys.exit(1)

        if not path.is_file():
            print(f"Ошибка: '{file_path}' не является файлом", file=sys.stderr)
            sys.exit(1)


def main():
    """Основная функция CLI."""

    parser = create_parser()
    args = parser.parse_args()

    # Проверка файлов
    validate_files(args.files)

    try:
        # Чтение данных из всех файлов
        data = read_csv_files(args.files)

        # Генерация отчета
        report = generate_report(data, report_type=args.report)

        # Вывод отчета
        print(report)

    except Exception as e:
        print(f"Ошибка при обработке данных: {e}", file=sys.stderr)

        sys.exit(1)


if __name__ == "__main__":
    main()
