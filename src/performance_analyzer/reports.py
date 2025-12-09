from typing import List, Dict, Any
from tabulate import tabulate
from .core import Developer, calculate_position_performance


def gen_performance_report(position_stats: Dict[str, Dict[str, Any]]) -> str:

    """
    Генерация отчета о производительности по позициям.

    Args:
        position_stats: Статистика по позициям

    Returns:
        Строка с отформатированной таблицей

    """
    # Преобразование данных для таблицы

    table_data = []

    for position, stats in position_stats.items():
        table_data.append([position, f"{stats['avg_performance']:.2f}"])

    # Сортировка по средней эффективности (по убыванию)
    table_data.sort(key=lambda x: float(x[1]), reverse=True)

    headers = ["Position", "Avg Performance"]

    return tabulate(table_data, headers=headers, tablefmt="grid", floatfmt=".2f")


def generate_report(developers: List[Developer],
                    report_type: str = "performance") -> str:
    """
    Генерация отчета указанного типа.

    Args:
        developers: Список разработчиков
        report_type: Тип отчета

    Returns:
        Строка с отформатированным отчетом

    """

    if report_type == "performance":
        position_stats = calculate_position_performance(developers)
        return gen_performance_report(position_stats)

    elif report_type == "team_performance":

        # Пример для нового типа отчета (можно расширять)
        team_stats = {}

        for developer in developers:
            if developer.team not in team_stats:
                team_stats[developer.team] = {"total_performance": 0.0, "count": 0}
            team_stats[developer.team]["total_performance"] += developer.performance
            team_stats[developer.team]["count"] += 1

        # Преобразование для таблицы
        table_data = []
        for team, stats in team_stats.items():
            avg_perf = stats["total_performance"] / stats["count"]
            table_data.append([team, f"{avg_perf:.2f}"])

        table_data.sort(key=lambda x: float(x[1]), reverse=True)
        headers = ["Team", "Avg Performance"]
        return tabulate(table_data, headers=headers, tablefmt="grid")

    else:
        raise ValueError(f"Unknown report type: {report_type}")
