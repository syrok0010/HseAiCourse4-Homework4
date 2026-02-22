# Документация Homework 4

## Архитектура

Пайплайн обработки данных реализован через паттерн **Chain of Responsibility**.

Каждый обработчик (`DataHandler`) наследуется от абстрактного класса и реализует метод `process()`, который принимает DataFrame и возвращает DataFrame.

## Обработчики

| Обработчик | Описание |
|------------|----------|
| `InitialClearHandler` | Удаление дубликатов, очистка пробелов |
| `SalaryHandler` | Парсинг зарплат с конвертацией в рубли по курсу ЦБ |
| `DemographicsHandler` | Извлечение пола и возраста |
| `ExperienceEducationHandler` | Парсинг опыта работы и уровня образования |
| `WorkPositionHandler` | Извлечение уровня должности (junior/middle/senior/lead) и категории |
| `CategoricalFeaturesHandler` | One-Hot Encoding для городов, занятости, графика |
| `InteractionFeaturesHandler` | Полиномиальные признаки |
| `FilterColumnsHandler` | Удаление исход колонок |
ных текстовых| `ScaleValuesHandler` | StandardScaler + log-трансформация целевой переменной |

## Зависимости между ДЗ

- **Homework 4** → выходные данные: `x_data.npy`, `y_data.npy`
- **Homework 5** → входные данные: `x_data.npy`, `y_data.npy` (из HW4)
- **Homework 6** → входные данные: `x_data.npy`, `y_data.npy` (из HW4), классификация вместо регрессии
