import re
import xml.etree.ElementTree as ET
from typing import Dict

import requests

CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"


def get_cbr_rates() -> Dict[str, float]:
    """Загружает актуальные курсы валют с API ЦБ РФ.

    Returns:
        Dict[str, float]: Словарь, где ключ — строковый код валюты (или его обозначение в резюме),
            а значение — курс для перевода в рубли.
    """
    rates = {'RUB': 1.0, 'руб.': 1.0}

    with requests.get(CBR_URL, timeout=10) as response:
        response.raise_for_status()

        tree = ET.fromstring(response.content)
        for valute in tree.findall('Valute'):
            code = valute.find('CharCode').text
            nominal = int(valute.find('Nominal').text)
            value = float(valute.find('Value').text.replace(',', '.'))
            rates[code] = value / nominal

    mapping = {
        'бел.руб.': rates.get('BYN', 30.0),
        'грн.': rates.get('UAH', 2.5),
        'сум': rates.get('UZS', 0.007),
        'KGS': rates.get('KGS', 1.0),
        'AZN': rates.get('AZN', 50.0),
        'KZT': rates.get('KZT', 0.2),
        'USD': rates.get('USD', 90.0),
        'EUR': rates.get('EUR', 100.0)
    }
    rates.update(mapping)
    return rates
