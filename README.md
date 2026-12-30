RecurringStack Python Client
The official Python client for the RecurringStack API.
RecurringStack provides a unified platform for managing customer accounts, subscriptions, billing, products, support tickets, and other essential business operations.
This Python package helps you integrate RecurringStack into Python applications without manually constructing API requests.
Requirements
Python 3.10 or later (if your `pyproject.toml` still declares Python 3.8, update this line to match your supported versions)
A RecurringStack account
Valid RecurringStack API credentials
Installation
After publication on PyPI, install with:
```bash
python -m pip install recurringstack
```
Alternatively, install directly from GitHub:
```bash
python -m pip install git+https://github.com/recurringstack/recurringstack-python.git
```
Or install from a local source checkout:
```bash
python -m pip install .
```
Quick Start
Import the client, provide your API credentials, and make a request:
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
Replace the placeholders with your RecurringStack credentials. Never commit real credentials to source control. In production, load them from environment variables or another secure configuration source.
Working with Customer Accounts
List Customer Accounts
```python
accounts = client.listAccount({"results_per_page": "10"})
print(accounts)
```
Retrieve a Specific Customer Account
```python
accounts = client.listAccount({
    "customer_account_id": "your-customer-account-id"
})
print(accounts)
```
These examples assume you have already initialized `client` as shown in the Quick Start.
Response Formats
The client supports JSON and XML responses through the `response_format` option.
`response_format="json"`: Parsed responses are Python dictionaries or lists.
`response_format="xml"`: Parsed responses are `xml.etree.ElementTree.Element` objects.
`response_type="clean"` (default): Returns parsed response data.
`response_type=""`: Returns raw response text.
For example, to request XML, initialize the client with `response_format="xml"` instead of `"json"`.
Error Handling
The client raises `ApiException` for invalid configuration, request failures, and API errors.
```python
try:
    accounts = client.listAccount({"results_per_page": "10"})
    print(accounts)
except ApiException as error:
    print("API Error:", error.get_exception_message())
```
Running the Included Example
From a source checkout, run the read-only example:
```bash
python src/test.py
```
Note: If your local `src/test.py` still reads `RS_API_KEY`, `RS_USER_KEY`, and `RS_BRAND_ID` from environment variables, update that example to match the Quick Start before running it.
Running Tests
```bash
python -m unittest discover -s tests -v
```
Documentation
RecurringStack Website
API Documentation
GitHub Repository
License
Licensed under the MIT License.
Copyright © 2026 Hawkins Technology Group LLC.
See the LICENSE file for details.