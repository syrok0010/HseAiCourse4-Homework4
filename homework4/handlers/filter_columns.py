import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import (
    COLUMN_GENDER_AGE,
    COLUMN_RAW_SALARY,
    COLUMN_POSITION,
    COLUMN_CITY,
    COLUMN_EMPLOYMENT,
    COLUMN_SCHEDULE,
    COLUMN_EXPERIENCE,
    COLUMN_LAST_JOB,
    COLUMN_LAST_POSITION,
    COLUMN_EDUCATION,
    COLUMN_RESUME_UPDATE,
    COLUMN_AUTO,
)


class FilterColumnsHandler(DataHandler):
    """Фильтрует колонки датафрейма.

    Удаляет исходные сырые текстовые колонки, оставляя только сконструированные
    числовые признаки и целевую переменную.
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        drop_cols = [
            'Unnamed: 0',
            COLUMN_GENDER_AGE,
            COLUMN_RAW_SALARY,
            COLUMN_POSITION,
            COLUMN_CITY,
            COLUMN_EMPLOYMENT,
            COLUMN_SCHEDULE,
            COLUMN_EXPERIENCE,
            COLUMN_LAST_JOB,
            COLUMN_LAST_POSITION,
            COLUMN_EDUCATION,
            COLUMN_RESUME_UPDATE,
            COLUMN_AUTO,
        ]

        available_drop = [c for c in drop_cols if c in df.columns]
        return df.drop(columns=available_drop)
