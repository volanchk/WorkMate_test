from typing import List
from .core import read_csv_file, Developer


def read_csv_files(file_paths: List[str]) -> List[Developer]:
    """
    Чтение данных из нескольких CSV файлов.

    Args:
        file_paths: Список путей к файлам

    Returns:
        Объединенный список разработчиков из всех файлов
    """
    all_developers = []

    for file_path in file_paths:
        developers = read_csv_file(file_path)
        all_developers.extend(developers)

    return all_developers
