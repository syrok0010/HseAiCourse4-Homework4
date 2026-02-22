from abc import ABC, abstractmethod
from typing import Optional, Any


class DataHandler(ABC):
    """Базовый абстрактный класс для реализации цепочки обязанностей."""

    def __init__(self, next_handler: Optional['DataHandler'] = None):
        self._next_handler = next_handler

    def set_next(self, handler: 'DataHandler') -> 'DataHandler':
        """Устанавливает следующий обработчик в цепочке.

        Args:
            handler: Следующий обработчик в цепочке.

        Returns:
            DataHandler: Возвращает переданный обработчик для возможности цепочки вызовов.
        """
        self._next_handler = handler
        return handler

    @abstractmethod
    def process(self, data: Any) -> Any:
        """Метод обработки данных, который должен быть реализован в подклассах.

        Args:
            data: Данные для обработки.

        Returns:
            Any: Обработанные данные.
        """
        pass

    def handle(self, data: Any) -> Any:
        """Запускает обработку текущим звеном и передает результат следующему.

        Args:
            data: Данные для обработки.

        Returns:
            Any: Результат обработки всей цепочки.
        """
        processed_data = self.process(data)
        if self._next_handler:
            return self._next_handler.handle(processed_data)
        return processed_data
