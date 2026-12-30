"""Focused tests for the Python API client."""

import json
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from recurringstack import ApiException, RecurringStack


class FakeResponse:
    """Small stand-in for a requests response in offline tests."""

    def __init__(self, status_code=200, text="{}"):
        self.status_code = status_code
        self.text = text


class RecurringStackClientTests(unittest.TestCase):
    def make_client(self, **options):
        settings = {
            "key": "test-key",
            "user_key": "test-user-key",
            "brand_id": "test-brand",
        }
        settings.update(options)
        return RecurringStack(**settings)

    def test_account_list_uses_get_query_and_returns_decoded_json(self):
        payload = {"accounts": [{"customer_account_id": "account-1"}]}
        client = self.make_client()

        with patch(
            "recurringstack._client.requests.Session.request",
            return_value=FakeResponse(text=json.dumps(payload)),
        ) as send:
            result = client.listAccount({"customer_account_id": "account-1"})

        self.assertEqual(payload, result)
        args, kwargs = send.call_args
        self.assertEqual(("GET", "https://api.recurringstack.com/json/Account/List"), args)
        self.assertEqual(
            {"customer_account_id": "account-1"}, kwargs["params"]
        )
        self.assertEqual("test-user-key", kwargs["headers"]["X-User-Key"])

    def test_scalar_delete_method_sends_form_data(self):
        client = self.make_client(response_type="")

        with patch(
            "recurringstack._client.requests.Session.request",
            return_value=FakeResponse(text='{"success": true}'),
        ) as send:
            result = client.deleteAccount("account-1")

        self.assertEqual('{"success": true}', result)
        self.assertEqual({"customer_account_id": "account-1"}, send.call_args.kwargs["data"])

    def test_api_error_in_json_response_has_debug_details(self):
        client = self.make_client()
        response_body = json.dumps(
            {"exception": {"message": "Account not found", "code": 404}}
        )

        with patch(
            "recurringstack._client.requests.Session.request",
            return_value=FakeResponse(text=response_body),
        ):
            with self.assertRaises(ApiException) as raised:
                client.deleteAccount("missing")

        error = raised.exception
        self.assertEqual("Account not found", error.get_exception_message())
        self.assertEqual(404, error.get_exception_code())
        self.assertEqual(response_body, error.debug_error()["response"])

    def test_non_success_status_includes_status_and_response(self):
        client = self.make_client()

        with patch(
            "recurringstack._client.requests.Session.request",
            return_value=FakeResponse(503, "service unavailable"),
        ):
            with self.assertRaises(ApiException) as raised:
                client.listAccount()

        self.assertEqual(503, raised.exception.http_status_code)
        self.assertEqual("service unavailable", raised.exception.response)

    def test_clean_xml_response_is_an_element(self):
        client = self.make_client(response_format="xml")

        with patch(
            "recurringstack._client.requests.Session.request",
            return_value=FakeResponse(text="<response><result>ok</result></response>"),
        ):
            result = client.listAccount()

        self.assertIsInstance(result, ElementTree.Element)
        self.assertEqual("ok", result.findtext("result"))

    def test_configuration_requires_user_key_and_brand(self):
        with self.assertRaises(ApiException):
            RecurringStack(user_key="", brand_id="brand")
        with self.assertRaises(ApiException):
            RecurringStack(user_key="user", brand_id="")


if __name__ == "__main__":
    unittest.main()
