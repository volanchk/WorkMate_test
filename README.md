# Performance Analyzer

Скрипт для анализа эффективности работы разработчиков на основе CSV файлов.

## Установка

```bash
# Клонирование репозитория
git clone <repository-url>
cd performanalyzer

# Установка зависимостей
pip install -e .

# Или для разработки
pip install -r requirements-dev.txt

# Пример запуска
analyze-performance --files file1.csv file2.csv --report performance

# Или с помощью Python модуля
python -m performance_analyzer.cli --files file1.csv --report performance