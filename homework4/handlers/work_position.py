import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import (
    COLUMN_POSITION,
    COLUMN_SENIORITY_LEVEL,
    COLUMN_JOB_CATEGORY,
    SENIORITY_KEYWORDS,
    JOB_CATEGORIES,
)


class WorkPositionHandler(DataHandler):
    """Извлекает уровень должности и категорию работы из названия позиции.

    Критически важный признак для предсказания зарплаты.
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        def extract_seniority(text: str) -> int:
            if pd.isnull(text):
                return 1
            text_lower = str(text).lower()

            for keyword in SENIORITY_KEYWORDS['lead']:
                if keyword in text_lower:
                    return 4
            for keyword in SENIORITY_KEYWORDS['senior']:
                if keyword in text_lower:
                    return 3
            for keyword in SENIORITY_KEYWORDS['middle']:
                if keyword in text_lower:
                    return 2
            for keyword in SENIORITY_KEYWORDS['junior']:
                if keyword in text_lower:
                    return 0
            return 1

        def extract_job_category(text: str) -> str:
            if pd.isnull(text):
                return 'other'
            text_lower = str(text).lower()

            priority_order = ['data_science', 'devops', 'project_manager', 'developer',
                             'qa', 'analyst', 'sysadmin', 'security', 'designer',
                             'marketing', 'sales', 'hr', 'support', 'manager', 'engineer']

            for category in priority_order:
                keywords = JOB_CATEGORIES.get(category, [])
                for keyword in keywords:
                    if keyword in text_lower:
                        return category
            return 'other'

        df[COLUMN_SENIORITY_LEVEL] = df[COLUMN_POSITION].apply(extract_seniority)

        df[COLUMN_JOB_CATEGORY] = df[COLUMN_POSITION].apply(extract_job_category)

        df = pd.get_dummies(df, columns=[COLUMN_JOB_CATEGORY], prefix='Job')

        bool_cols = df.select_dtypes(include=['bool']).columns
        df[bool_cols] = df[bool_cols].astype(int)

        return df
