import os
import sys
import traceback
import numpy as np
import pandas as pd

from homework4.handlers import (
    InitialClearHandler,
    SalaryHandler,
    DemographicsHandler,
    ExperienceEducationHandler,
    WorkPositionHandler,
    CategoricalFeaturesHandler,
    InteractionFeaturesHandler,
    FilterColumnsHandler,
    ScaleValuesHandler
)

TARGET_FILE_X = "x_data.npy"
TARGET_FILE_Y = "y_data.npy"

if __name__ == "__main__":
    csv_path = ""
    if len(sys.argv) < 2:
        print("Использование: python Homework4.py <path_to_hh.csv>")
        sys.exit(1)
    else:
        csv_path = sys.argv[1]

    pipeline_steps = [
        InitialClearHandler(),
        SalaryHandler(),
        DemographicsHandler(),
        ExperienceEducationHandler(),
        WorkPositionHandler(),
        CategoricalFeaturesHandler(),
        InteractionFeaturesHandler(),
        FilterColumnsHandler(),
        ScaleValuesHandler()
    ]

    for i in range(len(pipeline_steps) - 1):
        pipeline_steps[i].set_next(pipeline_steps[i + 1])

    try:
        print(f"Старт обработки: {csv_path}")
        raw_df = pd.read_csv(csv_path)
        print(f"Загружено строк: {len(raw_df):,}")

        result_x, result_y = pipeline_steps[0].handle(raw_df)

        print("\nОбработка завершена успешно.")
        print(f"  Признаков: {result_x.shape[1]}")
        print(f"  Примеров: {result_x.shape[0]:,}")
        print("  Целевая переменная: log(Salary_RUB)")
        print("\nСохранение...")

        np.save(TARGET_FILE_X, result_x)
        np.save(TARGET_FILE_Y, result_y)

        print(f"Файлы сохранены:\n - {os.path.abspath(TARGET_FILE_X)}\n - {os.path.abspath(TARGET_FILE_Y)}")
    except FileNotFoundError:
        print(f"Ошибка: Файл '{csv_path}' не найден.")
    except Exception as e:
        print(f"Критическая ошибка: {e}")
        traceback.print_exc()
