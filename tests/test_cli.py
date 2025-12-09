import pytest
import tempfile
from pathlib import Path
from src.performance_analyzer.cli import create_parser, validate_files


def test_create_parser():
    """Тест создания парсера аргументов."""
    parser = create_parser()

    # Проверка наличия аргументов
    assert "--files" in parser.format_help()
    assert "--report" in parser.format_help()


def test_validate_files_existing_file():
    """Тест проверки существующих файлов."""
    with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
        temp_path = f.name

    try:
        # Не должно вызывать исключений
        validate_files([temp_path])
    finally:
        Path(temp_path).unlink()


def test_validate_files_nonexistent_file():
    """Тест проверки несуществующих файлов."""
    with pytest.raises(SystemExit) as exc_info:
        validate_files(["nonexistent_file.csv"])

    assert exc_info.value.code == 1


def test_validate_files_directory_instead_of_file():
    """Тест проверки директории вместо файла."""
    with tempfile.TemporaryDirectory() as temp_dir:
        with pytest.raises(SystemExit) as exc_info:
            validate_files([temp_dir])

        assert exc_info.value.code == 1
