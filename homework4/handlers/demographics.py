import re

import numpy as np
import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import COLUMN_GENDER_AGE, COLUMN_GENDER, COLUMN_AGE, GENDER_MALE, GENDER_FEMALE


class DemographicsHandler(DataHandler):
    """Извлекает пол и возраст кандидата из объединенного столбца.

    Заполняет пропуски в возрасте медианным значением.
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        def parse_gender(val: str) -> int:
            val_lower = str(val).lower()
            if any(kw in val_lower for kw in GENDER_MALE):
                return 1
            if any(kw in val_lower for kw in GENDER_FEMALE):
                return 0
            return 1

        def parse_age(val: str) -> float:
            match = re.search(r'(\d+)\s+(год|лет|year)', str(val))
            if match:
                return int(match.group(1))
            return np.nan

        df[COLUMN_GENDER] = df[COLUMN_GENDER_AGE].apply(parse_gender)
        df[COLUMN_AGE] = df[COLUMN_GENDER_AGE].apply(parse_age)
        df[COLUMN_AGE] = df[COLUMN_AGE].fillna(df[COLUMN_AGE].median())
        return df
