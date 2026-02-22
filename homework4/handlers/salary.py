import re
from typing import Union

import numpy as np
import pandas as pd

from homework4.base_handler import DataHandler
from homework4.constants import (
    COLUMN_RAW_SALARY,
    COLUMN_SALARY_RUB,
    SALARY_MIN,
    SALARY_MAX,
)
from homework4.handlers.cbr_rates import get_cbr_rates


class SalaryHandler(DataHandler):
    """Преобразует зарплаты в рубли, используя актуальные курсы валют.

    Удаляет выбросы на основе межквартильного размаха.
    """

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        rates = get_cbr_rates()

        def parse_salary(val: Union[str, float]) -> float:
            if pd.isnull(val) or val == 'nan':
                return np.nan

            clean_val = re.sub(r'\s+', ' ', str(val)).strip()
            match = re.search(r'([\d\s]+)\s*(\D+)', clean_val)
            if not match:
                return np.nan

            amount_str = match.group(1).replace(' ', '')
            currency_str = match.group(2).strip()

            try:
                amount = float(amount_str)
            except ValueError:
                return np.nan

            rate = rates.get(
                currency_str, rates.get(
                    currency_str.upper(), 1.0))
            return amount * rate

        df[COLUMN_SALARY_RUB] = df[COLUMN_RAW_SALARY].apply(parse_salary)
        df = df.dropna(subset=[COLUMN_SALARY_RUB])

        df = df[(df[COLUMN_SALARY_RUB] > SALARY_MIN) & (df[COLUMN_SALARY_RUB] < SALARY_MAX)]
        return df
