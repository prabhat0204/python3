from typing import Any

class UnauthorizedAccessException(Exception):
    def __init__(self, message: str = "Unauthorized access") -> None:
        self.message = message
        super().__init__(self.message)

class NoFundsFoundException(Exception):
    def __init__(self, message: str = "No funds found") -> None:
        self.message = message
        super().__init__(self.message)