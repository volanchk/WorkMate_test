from dataclasses import dataclass
from typing import List, Dict, Any
import csv


# Fabric method!
@dataclass
class Developer:
    """Класс для представления данных о разработчике."""

    name: str
    position: str
    completed_tasks: int
    performance: float
    skills: str
    team: str
    experience_years: int

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Developer":
        """Создание экземпляра Developer из словаря."""

        return cls(
            name=data["name"],
            position=data["position"],
            completed_tasks=int(data["completed_tasks"]),
            performance=float(data["performance"]),
            skills=data["skills"],
            team=data["team"],
            experience_years=int(data["experience_years"]),
        )


def read_csv_file(file_path: str) -> List[Developer]:
    """Чтение данных из CSV файла."""

    developers = []

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            developer = Developer.from_dict(row)
            developers.append(developer)

    return developers


def calculate_position_performance(
    developers: List[Developer],
) -> Dict[str, Dict[str, Any]]:
    """
    Расчет средней эффективности по позициям.

    Returns:
        Словарь с ключами - названия позиций, значениями - словари с:
            - avg_performance: средняя эффективность
            - count: количество разработчиков на позиции
    """
    position_stats = {}

    for developer in developers:
        if developer.position not in position_stats:
            position_stats[developer.position] = {"total_performance": 0.0,
                                                  "count": 0}

        stats = position_stats[developer.position]
        stats["total_performance"] += developer.performance
        stats["count"] += 1

    # Расчет средних значений
    result = {}
    for position, stats in position_stats.items():
        result[position] = {
            "avg_performance": stats["total_performance"] / stats["count"],
            "count": stats["count"],
        }

    return result
