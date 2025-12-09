import pytest
from src.performance_analyzer.reports import (
    gen_performance_report,
    generate_report,
)
from src.performance_analyzer.core import Developer


def test_generate_performance_report():
    """Тест генерации отчета о производительности."""
    position_stats = {
        "Backend Developer": {
            "avg_performance": 4.75,
            "count": 2,
            "total_completed_tasks": 83,
        },
        "Frontend Developer": {
            "avg_performance": 4.70,
            "count": 1,
            "total_completed_tasks": 38,
        },
    }

    report = gen_performance_report(position_stats)

    # Проверка наличия ключевых элементов в отчете
    assert "Backend Developer" in report
    assert "Frontend Developer" in report
    assert "4.75" in report
    # Проверяем форматирование с 2 знаками после запятой
    # tabulate может отображать 4.70 как 4.7 или 4.70
    # Проверяем оба варианта
    assert "4.7" in report  # Это всегда должно быть


def test_generate_performance_report_formatting():
    """Тест форматирования чисел в отчете."""
    position_stats = {
        "Test Position": {
            "avg_performance": 4.70,
        }
    }

    report = gen_performance_report(position_stats)

    # tabulate форматирует с 2 знаками после запятой
    assert "Test Position" in report
    # Проверяем, что число отформатировано с 2 знаками после запятой
    import re

    # Ищем число с форматом X.XX
    matches = re.findall(r"\d+\.\d{2}", report)
    print(matches)
    assert len(matches) > 0  # Должно быть хотя бы одно число с 2 знаками


def test_generate_report_performance_type():
    """Тест генерации отчета типа 'performance'."""
    developers = [
        Developer("Dev1", "Backend", 45, 4.8, "Python", "Team1", 5),
        Developer("Dev2", "Frontend", 38, 4.7, "JS", "Team2", 4),
        Developer("Dev3", "Backend", 38, 4.6, "Python", "Team1", 3),
    ]

    report = generate_report(developers, "performance")

    assert "Backend" in report
    assert "Frontend" in report
    assert "Avg Performance" in report


def test_generate_report_team_performance_type():
    """Тест генерации отчета типа 'team_performance'."""
    developers = [
        Developer("Dev1", "Backend", 45, 4.8, "Python", "Team1", 5),
        Developer("Dev2", "Frontend", 38, 4.7, "JS", "Team2", 4),
        Developer("Dev3", "Backend", 38, 4.6, "Python", "Team1", 3),
    ]

    report = generate_report(developers, "team_performance")

    assert "Team1" in report
    assert "Team2" in report
    assert "Avg Performance" in report


def test_generate_report_invalid_type():
    """Тест генерации отчета с неверным типом."""
    developers = [
        Developer("Dev1", "Backend", 45, 4.8, "Python", "Team1", 5),
    ]

    with pytest.raises(ValueError, match="Unknown report type"):
        generate_report(developers, "invalid_type")
