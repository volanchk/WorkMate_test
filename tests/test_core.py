import pytest
import tempfile
import csv
from pathlib import Path
from src.performance_analyzer.core import (
    Developer,
    read_csv_file,
    calculate_position_performance,
)


def test_developer_from_dict():
    """Тест создания Developer из словаря."""
    data = {
        "name": "John Doe",
        "position": "Backend Developer",
        "completed_tasks": "45",
        "performance": "4.8",
        "skills": "Python, Django",
        "team": "API Team",
        "experience_years": "5",
    }

    developer = Developer.from_dict(data)

    assert developer.name == "John Doe"
    assert developer.position == "Backend Developer"
    assert developer.completed_tasks == 45
    assert developer.performance == 4.8
    assert developer.skills == "Python, Django"
    assert developer.team == "API Team"
    assert developer.experience_years == 5


def test_read_csv_file():
    """Тест чтения CSV файла."""
    # Создание временного CSV файла
    csv_content = """name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,"Python, Django",API Team,5
Maria Petrova,Frontend Developer,38,4.7,"React, TypeScript",Web Team,4"""

    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write(csv_content)
        temp_path = f.name

    try:
        developers = read_csv_file(temp_path)

        assert len(developers) == 2
        assert developers[0].name == "Alex Ivanov"
        assert developers[0].position == "Backend Developer"
        assert developers[0].performance == 4.8
        assert developers[1].name == "Maria Petrova"
        assert developers[1].position == "Frontend Developer"
        assert developers[1].performance == 4.7

    finally:
        Path(temp_path).unlink()


def test_calculate_position_performance():
    """Тест расчета производительности по позициям."""
    developers = [
        Developer("Dev1", "Backend", 10, 4.5, "Python", "Team1", 3),
        Developer("Dev2", "Backend", 20, 4.7, "Python", "Team1", 5),
        Developer("Dev3", "Frontend", 15, 4.3, "JS", "Team2", 2),
        Developer("Dev4", "Frontend", 25, 4.9, "JS", "Team2", 4),
        Developer("Dev5", "Frontend", 30, 4.1, "JS", "Team2", 3),
    ]

    stats = calculate_position_performance(developers)

    assert "Backend" in stats
    assert "Frontend" in stats

    # Проверка Backend
    backend_stats = stats["Backend"]
    assert backend_stats["avg_performance"] == pytest.approx((4.5 + 4.7) / 2)

    # Проверка Frontend
    frontend_stats = stats["Frontend"]
    assert frontend_stats["avg_performance"] == pytest.approx((4.3 + 4.9 + 4.1) / 3)
