"""Exceptions raised by the RecurringStack API client."""

from typing import Any, Dict, Optional


class ApiException(Exception):
    """An API or HTTP error, with optional request and response details."""

    def __init__(
        self,
        message: str,
        code: Any = 0,
        http_status_code: Optional[int] = None,
        request: Any = None,
        response: Any = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.http_status_code = http_status_code
        self.request = request
        self.response = response

    def error_as_object(self) -> Dict[str, Any]:
        """Return the error code and message in a dictionary."""
        return {"code": self.code, "message": str(self)}

    def get_exception_message(self) -> str:
        """Return only the error message."""
        return str(self)

    def get_exception_code(self) -> Any:
        """Return only the application error code."""
        return self.code

    def debug_error(self) -> Dict[str, Any]:
        """Return the status, error, request summary, and response body."""
        return {
            "http_status_code": self.http_status_code,
            "exception": self.error_as_object(),
            "request": self.request,
            "response": self.response,
        }
