import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import (
    COLUMN_AGE,
    COLUMN_EXPERIENCE_MONTHS,
    COLUMN_SENIORITY_LEVEL,
    COLUMN_IS_MOSCOW,
    COLUMN_IS_SPB,
    COLUMN_EDUCATION_LEVEL,
    COLUMN_AGE_EXPERIENCE_RATIO,
    COLUMN_EXPERIENCE_SQUARED,
    COLUMN_AGE_SQUARED,
    COLUMN_EXPERIENCE_YEARS,
    COLUMN_SENIOR_IN_MOSCOW,
    COLUMN_SENIOR_IN_SPB,
    COLUMN_EDUCATION_SENIORITY,
)


class InteractionFeaturesHandler(DataHandler):
    """Создает признаки взаимодействия и полиномиальные признаки.

    Захватывает нелинейные зависимости между базовыми признаками.
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        df[COLUMN_AGE_EXPERIENCE_RATIO] = df[COLUMN_AGE] / (df[COLUMN_EXPERIENCE_MONTHS] / 12 + 1)

        df[COLUMN_EXPERIENCE_SQUARED] = df[COLUMN_EXPERIENCE_MONTHS] ** 2

        df[COLUMN_AGE_SQUARED] = df[COLUMN_AGE] ** 2

        df[COLUMN_EXPERIENCE_YEARS] = df[COLUMN_EXPERIENCE_MONTHS] / 12

        if COLUMN_SENIORITY_LEVEL in df.columns and COLUMN_IS_MOSCOW in df.columns:
            df[COLUMN_SENIOR_IN_MOSCOW] = df[COLUMN_SENIORITY_LEVEL] * df[COLUMN_IS_MOSCOW]

        if COLUMN_SENIORITY_LEVEL in df.columns and COLUMN_IS_SPB in df.columns:
            df[COLUMN_SENIOR_IN_SPB] = df[COLUMN_SENIORITY_LEVEL] * df[COLUMN_IS_SPB]

        if COLUMN_SENIORITY_LEVEL in df.columns and COLUMN_EDUCATION_LEVEL in df.columns:
            df[COLUMN_EDUCATION_SENIORITY] = df[COLUMN_EDUCATION_LEVEL] * df[COLUMN_SENIORITY_LEVEL]

        return df
