from typing import Optional, Tuple

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from homework4.base_handler import DataHandler
from homework4.constants import COLUMN_SALARY_RUB


class ScaleValuesHandler(DataHandler):
    """Масштабирует признаки и целевую переменную.

    Разделяет датафрейм на матрицу признаков и целевой вектор.
    Применяет стандартизацию к признакам.
    Применяет log-трансформацию к целевой переменной для обработки
    скошенного распределения зарплат.
    """

    def __init__(self, log_transform_target: bool = True, next_handler: Optional['DataHandler'] = None):
        super().__init__(next_handler)
        self.log_transform_target = log_transform_target

    def process(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        x_df = df.drop(columns=[COLUMN_SALARY_RUB])
        y_series = df[COLUMN_SALARY_RUB]

        scaler = StandardScaler()
        x_scaled = scaler.fit_transform(x_df)

        if self.log_transform_target:
            y_values = np.log1p(y_series.to_numpy())
        else:
            y_values = y_series.to_numpy()

        return x_scaled, y_values
