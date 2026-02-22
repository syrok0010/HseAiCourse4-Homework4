import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import (
    COLUMN_CITY,
    COLUMN_SCHEDULE,
    COLUMN_EMPLOYMENT,
    COLUMN_RELOCATION,
    COLUMN_BUSINESS_TRIP,
    COLUMN_IS_MILLION_CITY,
    COLUMN_IS_MOSCOW,
    COLUMN_IS_SPB,
    COLUMN_IS_FOREIGN_CITY,
    COLUMN_MAIN_SCHEDULE,
    COLUMN_MAIN_EMPLOYMENT,
    MILLION_CITIES,
    MOSCOW_KEYWORDS,
    SPB_KEYWORDS,
    FOREIGN_CITIES,
    RELOCATION_READY,
    RELOCATION_NOT_READY,
    BUSINESS_TRIP_READY,
    BUSINESS_TRIP_NOT_READY,
)


class CategoricalFeaturesHandler(DataHandler):
    """Создает признаки на основе города, готовности к переезду и графика работы.

    Применяет One-Hot Encoding для категориальных признаков.
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        df[COLUMN_RELOCATION] = df[COLUMN_CITY].apply(
            lambda x: 1 if RELOCATION_READY in str(x).lower() and RELOCATION_NOT_READY not in str(x).lower() else 0
        )

        df[COLUMN_BUSINESS_TRIP] = df[COLUMN_CITY].apply(
            lambda x: 1 if BUSINESS_TRIP_READY in str(x).lower() and BUSINESS_TRIP_NOT_READY not in str(x).lower() else 0
        )

        def extract_city_name(val: str) -> str:
            return str(val).split(',')[0].strip().lower()

        def is_million_city(val: str) -> int:
            city_name = extract_city_name(val)
            return 1 if city_name in MILLION_CITIES else 0

        def is_moscow(val: str) -> int:
            city_name = extract_city_name(val)
            return 1 if any(kw in city_name for kw in MOSCOW_KEYWORDS) else 0

        def is_spb(val: str) -> int:
            city_name = extract_city_name(val)
            return 1 if any(kw in city_name for kw in SPB_KEYWORDS) else 0

        def is_foreign_city(val: str) -> int:
            city_name = extract_city_name(val)
            return 1 if any(kw in city_name for kw in FOREIGN_CITIES) else 0

        df[COLUMN_IS_MILLION_CITY] = df[COLUMN_CITY].apply(is_million_city)
        df[COLUMN_IS_MOSCOW] = df[COLUMN_CITY].apply(is_moscow)
        df[COLUMN_IS_SPB] = df[COLUMN_CITY].apply(is_spb)
        df[COLUMN_IS_FOREIGN_CITY] = df[COLUMN_CITY].apply(is_foreign_city)

        df[COLUMN_MAIN_SCHEDULE] = df[COLUMN_SCHEDULE].apply(
            lambda x: str(x).split(',')[0].strip())
        df[COLUMN_MAIN_EMPLOYMENT] = df[COLUMN_EMPLOYMENT].apply(
            lambda x: str(x).split(',')[0].strip())

        df = pd.get_dummies(
            df,
            columns=[
                COLUMN_MAIN_SCHEDULE,
                COLUMN_MAIN_EMPLOYMENT],
            drop_first=True)

        bool_cols = df.select_dtypes(include=['bool']).columns
        df[bool_cols] = df[bool_cols].astype(int)

        return df
