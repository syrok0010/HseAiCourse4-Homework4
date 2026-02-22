# Homework 4 — Парсинг и предобработка данных hh.ru

Пайплайн для парсинга и предобработки резюме с hh.ru.

## Структура проекта

```
Homework4/
├── homework4/                  # Основной пакет
│   ├── __init__.py
│   ├── base_handler.py         # Базовый абстрактный класс (Chain of Responsibility)
│   ├── constants.py            # Все константы и названия колонок
│   └── handlers/               # Обработчики данных (по принципу SRP)
│       ├── __init__.py         # Экспорт всех обработчиков
│       ├── cbr_rates.py        # Курсы валют ЦБ РФ
│       ├── initial_clear.py    # Удаление дубликатов, очистка пробелов
│       ├── salary.py           # Парсинг зарплат + конвертация в рубли
│       ├── demographics.py     # Извлечение пола и возраста
│       ├── experience.py       # Парсинг опыта работы и образования
│       ├── work_position.py    # Извлечение уровня и категории должности
│       ├── categorical.py      # One-Hot Encoding городов, занятости, графика
│       ├── interaction.py      # Полиномиальные признаки
│       ├── filter_columns.py   # Удаление исходных текстовых колонок
│       └── scale.py            # StandardScaler + log-трансформация
├── docs/                       # Документация
│   └── architecture.md         # Архитектура пайплайна
├── app.py                      # CLI: python app.py <path_to_hh.csv>
├── requirements.txt            # Зависимости
└── .gitignore                  # Исключения git (data files, venv)
```

## Использование

```bash
python app.py path/to/hh.csv
```

Результат: `x_data.npy` (признаки) и `y_data.npy` (целевая переменная — зарплата в рублях).

## Зависимости

- pandas
- numpy
- scikit-learn
- requests

## Архитектура

Паттерн **Chain of Responsibility**: каждый обработчик реализует метод `process()`, который принимает DataFrame и возвращает DataFrame. Обработчики связаны через `set_next()`.

### KISS + SRP

Каждый файл содержит одну ответственность:
- `constants.py` — все константы
- `handlers/*.py` — по одному классу на файл

## Обработчики

| Обработчик | Файл | Функция |
|------------|------|---------|
| InitialClearHandler | initial_clear.py | Удаление дубликатов |
| SalaryHandler | salary.py | Парсинг зарплат, конвертация валют |
| DemographicsHandler | demographics.py | Пол, возраст |
| ExperienceEducationHandler | experience.py | Опыт работы, образование |
| WorkPositionHandler | work_position.py | Уровень должности, категория |
| CategoricalFeaturesHandler | categorical.py | One-Hot Encoding |
| InteractionFeaturesHandler | interaction.py | Полиномиальные признаки |
| FilterColumnsHandler | filter_columns.py | Удаление сырых колонок |
| ScaleValuesHandler | scale.py | StandardScaler, log-трансформация |
