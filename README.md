# RecurringStack Python client

This package provides a Python client for the RecurringStack API. It supports
account, subscription, product, support-ticket, and other API operations.

## Requirements and installation

Python 3.8 or later is required. After the package is published, install it
from PyPI with:

```powershell
python -m pip install recurringstack-py
```

To install from a source checkout instead:

```powershell
python -m pip install .
```

## Quick start

Set your API credentials in the current PowerShell session. Avoid putting real
credentials directly in scripts or source control:

```powershell
$env:RS_API_KEY = "your-api-key"
$env:RS_USER_KEY = "your-user-key"
$env:RS_BRAND_ID = "your-brand-id"
```

From a source checkout, run the included read-only example with:

```powershell
python src\test.py
```

```python
import os

from recurringstack import ApiException, RecurringStack

client = RecurringStack(
    key=os.environ["RS_API_KEY"],
    user_key=os.environ["RS_USER_KEY"],
    brand_id=os.environ["RS_BRAND_ID"],
    response_format="json",
    response_type="clean",
)

try:
    accounts = client.listAccount({"results_per_page": "10"})
    print(accounts)
except ApiException as error:
    print("RecurringStack request failed:", error.get_exception_message())
```

With JSON responses, parsed data is returned as Python dictionaries or lists.
With XML responses, it is returned as an
`xml.etree.ElementTree.Element`. The client raises `ApiException` for invalid
configuration, request failures, and API errors.

## More examples

Search for one specific customer account:

```python
accounts = client.listAccount(
    {"customer_account_id": "your-customer-account-id"}
)
```

The `response_type` option defaults to `"clean"` and returns parsed JSON or XML.
Set it to `""` if you need the raw response text. The read-only example script
in the source tree is `src/test.py`.

## Run tests

```powershell
python -m unittest discover -s tests -v
```
