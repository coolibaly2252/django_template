from abc import ABC, abstractmethod
from typing import Any, Dict


class UseCase(ABC):
    """Base class for all use cases."""

    @abstractmethod
    def execute(self, *args, **kwargs) -> Any:
        """Execute the use case."""
        pass


class ValidationError(Exception):
    """Exception raised when validation fails in a use case."""

    def __init__(self, errors: Dict[str, Any]):
        self.errors = errors
        super().__init__(str(errors))
