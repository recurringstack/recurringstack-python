"""Shared HTTP client implementation used by generated API methods."""

import json
import re
from typing import Any, Dict, Optional
from xml.etree import ElementTree

import requests

from .exceptions import ApiException


class _ApiClient:
    """Send authenticated requests and decode RecurringStack API responses."""

    def __init__(
        self,
        key: str = "",
        user_key: str = "",
        brand_id: str = "",
        response_format: str = "json",
        response_type: str = "clean",
        timeout: float = 10.0,
    ) -> None:
        self.response_format = response_format.lower()
        self.response_type = response_type.lower()
        self.key = key
        self.user_key = user_key
        self.brand_id = brand_id
        self.timeout = timeout

        if self.response_format not in ("json", "xml"):
            raise ApiException("'response_format' must be 'xml' or 'json'", 400)
        if self.response_type not in ("", "clean"):
            raise ApiException("'response_type' must be empty or 'clean'.", 400)
        if not self.user_key:
            raise ApiException("'user_key' is required.", 401)
        if not self.brand_id:
            raise ApiException(
                "Please specify a brand to work with using 'brand_id'.", 401
            )

        self._session = requests.Session()

    def _http(
        self, http_method: str, api_service: str, parameters: Dict[str, Any]
    ) -> Any:
        """Make one API request and return raw text or decoded response data."""
        url = (
            "https://api.recurringstack.com/"
            + self.response_format
            + "/"
            + api_service
        )
        headers = {
            "X-Api-Key": self.key,
            "X-User-Key": self.user_key,
            "X-Brand-Id": self.brand_id,
        }
        request_details = {"method": http_method, "url": url}
        request_arguments: Dict[str, Any] = {
            "headers": headers,
            "timeout": self.timeout,
        }

        if http_method.upper() == "GET":
            request_arguments["params"] = parameters
        else:
            request_arguments["data"] = parameters

        try:
            response = self._session.request(http_method, url, **request_arguments)
        except requests.RequestException as error:
            message = self._redact_secrets(str(error))
            raise ApiException(
                "Request Error: " + message,
                500,
                500,
                request_details,
            ) from error

        response_text = response.text
        if response.status_code != 200:
            raise ApiException(
                "http error",
                str(response.status_code),
                response.status_code,
                request_details,
                response_text,
            )

        decoded = self._decode_response(response_text, request_details, response)
        if self.response_type != "clean":
            return response_text
        return decoded

    def _decode_response(
        self, response_text: str, request_details: Dict[str, str], response: Any
    ) -> Any:
        """Parse JSON or XML and convert API-declared errors to ApiException."""
        try:
            if self.response_format == "json":
                decoded = json.loads(response_text)
                self._raise_for_json_error(decoded, request_details, response)
                return decoded

            decoded_xml = ElementTree.fromstring(response_text)
            exception_node = decoded_xml.find("exception")
            if exception_node is not None and (exception_node.text or "").strip():
                error_code = exception_node.attrib.get(
                    "code", str(response.status_code)
                )
                raise ApiException(
                    (exception_node.text or "").strip(),
                    error_code,
                    response.status_code,
                    request_details,
                    response_text,
                )
            return decoded_xml
        except ApiException:
            raise
        except (json.JSONDecodeError, ElementTree.ParseError) as error:
            raise ApiException(
                "Unable to decode API response: " + str(error),
                500,
                response.status_code,
                request_details,
                response_text,
            ) from error

    @staticmethod
    def _raise_for_json_error(
        decoded: Any, request_details: Dict[str, str], response: Any
    ) -> None:
        """Raise an ApiException when a JSON response contains an exception."""
        if not isinstance(decoded, dict) or not decoded.get("exception"):
            return

        api_error = decoded["exception"]
        if isinstance(api_error, dict):
            message = api_error.get("message") or api_error.get("exception")
            code = api_error.get("code")
            attributes = api_error.get("attributes")
            if code is None and isinstance(attributes, dict):
                code = attributes.get("code")
            if message is None:
                message = str(api_error)
        else:
            message = str(api_error)
            code = None

        raise ApiException(
            str(message),
            code if code is not None else str(response.status_code),
            response.status_code,
            request_details,
            response.text,
        )

    def _redact_secrets(self, message: str) -> str:
        """Hide authentication values if the HTTP library includes them."""
        for secret in (self.key, self.user_key, self.brand_id):
            if secret:
                message = message.replace(secret, "****")
        return re.sub(
            r"(key|user_key|brand_id)=\w+",
            r"\1=****",
            message,
            flags=re.IGNORECASE,
        )
