import pandas as pd

from homework4.base_handler import DataHandler


class InitialClearHandler(DataHandler):
    """Отвечает за базовую очистку данных: удаление дубликатов и лишних пробелов."""

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.drop_duplicates()
        obj_cols = df.select_dtypes(include=['object']).columns
        for col in obj_cols:
            df[col] = df[col].astype(str).str.replace('\xa0', ' ').str.strip()
        return df
