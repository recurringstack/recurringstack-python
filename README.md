![RecurringStack Logo](https://raw.githubusercontent.com/recurringstack/recurringstack-python/main/images/recurring_stack_logo-whitebg.png)

# RecurringStack Python Client

Official Python client for the [RecurringStack API](https://recurringstack.com). Supports customer accounts, subscriptions, products, support tickets, and other API operations.

## Requirements

- Python 3.10 or later (confirm this matches `requires-python` in `pyproject.toml`)
- RecurringStack API credentials

## Installation

Once published on PyPI:

```bash
python -m pip install recurringstack
```

Until then, install from GitHub:

```bash
python -m pip install git+https://github.com/recurringstack/recurringstack-python.git
```

Or from a local checkout:

```bash
python -m pip install .
```

## Quick Start

```python
from recurringstack import ApiException, RecurringStack

client = RecurringStack(
    key="your-api-key",
    user_key="your-user-key",
    brand_id="your-brand-id",
    response_format="json",
    response_type="clean",
)

try:
    accounts = client.listAccount({"results_per_page": "10"})
    print(accounts)
except ApiException as error:
    print("RecurringStack request failed:", error.get_exception_message())
```

Replace placeholders with your own credentials. Never commit real credentials to source control; for production use, load them from a secure configuration source.

## Customer Account Examples

List accounts:

```python
accounts = client.listAccount({"results_per_page": "10"})
print(accounts)
```

Retrieve a specific account:

```python
accounts = client.listAccount({"customer_account_id": "your-customer-account-id"})
print(accounts)
```

These examples assume `client` is initialized as shown above.

## Response Formats

Two settings control responses:

- **`response_format`** requests `"json"` or `"xml"` from the API.
- **`response_type`** controls whether the SDK parses the response (`"clean"`) or returns raw text (`""`). Its default is `"clean"`.

| `response_format` | `response_type` | Returned Python value |
| --- | --- | --- |
| `"json"` | `"clean"` | Dictionary or list |
| `"json"` | `""` | JSON string |
| `"xml"` | `"clean"` | `xml.etree.ElementTree.Element` |
| `"xml"` | `""` | XML string |

### JSON: Parsed (`"clean"`)

For most Python applications, use:

```python
client = RecurringStack(
    key="your-api-key",
    user_key="your-user-key",
    brand_id="your-brand-id",
    response_format="json",
    response_type="clean",
)
accounts = client.listAccount({"results_per_page": "10"})
print(accounts)
```

The SDK converts the JSON response to Python dictionaries or lists.

### JSON: Raw (`""`)

Initialize the client with `response_format="json"` and `response_type=""` to receive the original JSON string. Then `print(accounts)` prints that string.

### XML: Parsed (`"clean"`)

Initialize the client with `response_format="xml"` and `response_type="clean"`.

The SDK returns an **already parsed** ElementTree element. To print formatted XML:

```python
import xml.etree.ElementTree as ET

accounts = client.listAccount({"results_per_page": "10"})
ET.indent(accounts, space="    ")
print(ET.tostring(accounts, encoding="unicode"))
```

**Do not call `ET.fromstring(accounts)`** here. `fromstring()` expects XML text, but the SDK has already parsed it. `ET.indent()` is available in Python 3.9+ and modifies the element's formatting whitespace.

### XML: Raw (`""`)

Initialize the client with `response_format="xml"` and `response_type=""` to receive the original XML string:

```python
accounts = client.listAccount({"results_per_page": "10"})
print(accounts)
```

### Which should you use?

- **JSON + clean:** Native Python dictionaries and lists; recommended for most applications.
- **JSON + empty:** Original JSON text.
- **XML + clean:** Navigate XML elements using ElementTree.
- **XML + empty:** Original XML text.

## Error Handling

The client raises `ApiException` for invalid configuration, request failures, and API errors.

```python
try:
    accounts = client.listAccount({"results_per_page": "10"})
    print(accounts)
except ApiException as error:
    print("API Error:", error.get_exception_message())
```

## Tests

Run unit tests from a source checkout:

```bash
python -m unittest discover -s tests -v
```

If your checkout includes `src/test.py`, it may still use environment variables for credentials; update it to match the Quick Start before running it.

## Documentation

- [RecurringStack Website](https://recurringstack.com)
- [API Documentation](https://recurringstack.com/docs/api)
- [GitHub Repository](https://github.com/recurringstack/recurringstack-python)

## License

MIT License. Copyright © 2026 Hawkins Technology Group LLC. See [LICENSE](LICENSE).
