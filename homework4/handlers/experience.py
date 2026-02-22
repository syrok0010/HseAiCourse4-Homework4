import re

import numpy as np
import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import (
    COLUMN_EXPERIENCE,
    COLUMN_EXPERIENCE_MONTHS,
    COLUMN_EDUCATION,
    COLUMN_EDUCATION_LEVEL,
    COLUMN_AGE,
    EXPERIENCE_MAX_MONTHS,
    EXPERIENCE_MIN_WORK_AGE,
    EDUCATION_MAP,
    EXPERIENCE_NOT_SPECIFIED,
)


class ExperienceEducationHandler(DataHandler):
    """Парсит опыт работы в месяцах и уровень образования.

    Кодирует образование в порядковую шкалу. Применяет защиту от выбросов:
        - опыт работы не может превышать 50 лет
        - опыт работы не может превышать возраст минус 10 лет
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        def parse_experience(val: str) -> float:
            if pd.isnull(val) or val == EXPERIENCE_NOT_SPECIFIED:
                return np.nan

            text = str(val)
            years, months = 0, 0

            y_match = re.search(r'(\d+)\s+(год|лет)', text)
            if y_match:
                years = int(y_match.group(1))

            m_match = re.search(r'(\d+)\s+(месяц)', text)
            if m_match:
                months = int(m_match.group(1))

            total = years * 12 + months

            if total > EXPERIENCE_MAX_MONTHS:
                return np.nan

            if total == 0 and not y_match and not m_match:
                return np.nan
            return float(total)

        df[COLUMN_EXPERIENCE_MONTHS] = df[COLUMN_EXPERIENCE].apply(parse_experience)

        exp_median = df[COLUMN_EXPERIENCE_MONTHS].median()
        df[COLUMN_EXPERIENCE_MONTHS] = df[COLUMN_EXPERIENCE_MONTHS].fillna(exp_median)

        if COLUMN_AGE in df.columns:
            max_possible_experience = (df[COLUMN_AGE] - EXPERIENCE_MIN_WORK_AGE) * 12

            invalid_experience_mask = df[COLUMN_EXPERIENCE_MONTHS] > max_possible_experience

            df.loc[invalid_experience_mask, COLUMN_EXPERIENCE_MONTHS] = np.minimum(
                df.loc[invalid_experience_mask, COLUMN_EXPERIENCE_MONTHS],
                max_possible_experience.loc[invalid_experience_mask]
            )

            df.loc[df[COLUMN_EXPERIENCE_MONTHS] < 0, COLUMN_EXPERIENCE_MONTHS] = exp_median

        def parse_education(val: str) -> int:
            val_lower = str(val).lower()
            for key, level in EDUCATION_MAP.items():
                if key in val_lower:
                    return level
            return 2

        df[COLUMN_EDUCATION_LEVEL] = df[COLUMN_EDUCATION].apply(parse_education)
        return df
