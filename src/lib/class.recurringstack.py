import requests
import json

class ApiException(Exception):
    """Custom exception for API errors."""

    def __init__(self, message, status_code, *args):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = args[0] if len(args) > 0 else {}
        self.raw_response = args[1] if len(args) > 1 else ""

    def __str__(self):
        return f"ApiException: {self.message} (Status Code: {self.status_code})"
    

class Api:
    """
    Represents the RecurringStack API client.
    """

    def __init__(self, auth=None):
        """
        Initializes the API client.

        Args:
            auth (dict, optional): Authentication details. Defaults to None.
                - response_format (str): 'xml' or 'json'.
                - key (str): API key.
                - user_key (str): User API key.
                - brand_id (str): Brand ID.
                - response_type (str): '' or 'clean'.
        """
        if auth is None:
            auth = {}

        self.response_format = auth.get('response_format', '').lower()
        self.key = auth.get('key', '')
        self.user_key = auth.get('user_key', '')
        self.brand_id = auth.get('brand_id', '')
        self.response_type = auth.get('response_type', '').lower()
        self.check_configuration()
        self.base_url = "https://api.recurringstack.com/v1/"

    def check_configuration(self):
        """
        Checks the initial configuration for validity.

        Raises:
            ApiException: If any configuration is invalid.
        """
        if self.response_format not in ('xml', 'json'):
            raise ApiException("'response_format' must be 'xml' or 'json'", 400)
        if self.response_type not in ('', 'clean'):
            raise ApiException("'response_type' must be empty or 'clean'.", 400)
        if not self.user_key:
            raise ApiException("'user_key' is required.", 401)
        if not self.brand_id:
            raise ApiException("Please specify a brand to work with using 'brand_id'.", 401)

    def http(self, method, endpoint, parameters=None):
        """
        Makes an HTTP request to the API.

        Args:
            method (str): HTTP method (GET, POST, PATCH, DELETE).
            endpoint (str): API endpoint.
            parameters (dict, optional): Request parameters. Defaults to None.

        Returns:
            dict or str: Parsed JSON response or raw response.

        Raises:
            ApiException: If the request fails.
        """
        headers = {
            'Content-Type': 'application/json' if self.response_format == 'json' else 'application/xml',
            'User-Key': self.user_key,
            'Brand-Id': self.brand_id,
        }

        url = self.base_url + endpoint
        
        try:
          if method == 'GET':
              response = requests.get(url, headers=headers, params=parameters)
          elif method == 'POST':
              response = requests.post(url, headers=headers, json=parameters)
          elif method == 'PATCH':
              response = requests.patch(url, headers=headers, json=parameters)
          elif method == 'DELETE':
              response = requests.delete(url, headers=headers, json=parameters)
          else:
            raise ApiException(f"Invalid http method: {method}", 400)
            

          response.raise_for_status()  # Raise an exception for bad status codes

          if self.response_format == 'json':
              content = response.json()
          else:
              content = response.text
          
          if self.response_type == 'clean':
            if type(content) == str:
              raise ApiException(f"Clean not supported with xml.", 400)
            return content
          else:
            return content

        except requests.exceptions.RequestException as e:
            try:
                error_content = response.json()
            except (json.JSONDecodeError, UnboundLocalError):
                error_content = response.text if 'response' in locals() else ""
            raise ApiException(f"HTTP Request failed: {e}", response.status_code if 'response' in locals() else 500, error_content, response.text if 'response' in locals() else "")

    # Brand Management
    def list_brand(self, parameters=None):
        return self.http('GET', 'Brand/List', parameters)

    def create_brand(self, parameters=None):
        return self.http('POST', 'Brand/Create', parameters)

    def update_brand(self, parameters=None):
        return self.http('PATCH', 'Brand/Update', parameters)

    def delete_brand(self, delete_brand_id):
        return self.http('DELETE', 'Brand/Delete', {'delete_brand_id': delete_brand_id})

    # Key Management
    def list_key(self, parameters=None):
        return self.http('GET', 'Key/List', parameters)

    def create_key(self, parameters=None):
        return self.http('POST', 'Key/Create', parameters)

    def update_key(self, parameters=None):
        return self.http('PATCH', 'Key/Update', parameters)

    def delete_key(self, api_key_id):
        return self.http('DELETE', 'Key/Delete', {'api_key_id': api_key_id})

    def restore_key(self, api_key_id):
        return self.http('PATCH', 'Key/Restore', {'api_key_id': api_key_id})

    # IAM Policy Management
    def list_iam_policy(self, parameters=None):
        return self.http('GET', 'IAMPolicy/List', parameters)

    def create_iam_policy(self, parameters=None):
        return self.http('POST', 'IAMPolicy/Create', parameters)

    def update_iam_policy(self, iam_policy_id):
        return self.http('PATCH', 'IAMPolicy/Update', {'IAM_policy_id': iam_policy_id})

    def delete_iam_policy(self, iam_policy_id):
        return self.http('DELETE', 'IAMPolicy/Delete', {'IAM_policy_id': iam_policy_id})

    def restore_iam_policy(self, iam_policy_id):
        return self.http('PATCH', 'IAMPolicy/Restore', {'IAM_policy_id': iam_policy_id})

    # Account Management
    def list_account(self, parameters=None):
        return self.http('GET', 'Account/List', parameters)

    def create_account(self, parameters=None):
        return self.http('POST', 'Account/Create', parameters)

    def update_account(self, parameters=None):
        return self.http('PATCH', 'Account/Update', parameters)

    def suspend_account(self, customer_account_id):
        return self.http('PATCH', 'Account/Suspend', {'customer_account_id': customer_account_id})

    def delete_account(self, customer_account_id):
        return self.http('DELETE', 'Account/Delete', {'customer_account_id': customer_account_id})

    def restore_account(self, customer_account_id):
        return self.http('PATCH', 'Account/Restore', {'customer_account_id': customer_account_id})

    # User Management
    def list_user(self, parameters=None):
        return self.http('GET', 'User/List', parameters)

    def create_user(self, parameters=None):
        return self.http('POST', 'User/Create', parameters)

    def update_user(self, parameters=None):
        return self.http('PATCH', 'User/Update', parameters)

    def suspend_user(self, user_id):
        return self.http('PATCH', 'User/Suspend', {'user_id': user_id})

    def delete_user(self, user_id):
        return self.http('PATCH', 'User/Delete', {'user_id': user_id})

    def restore_user(self, user_id):
        return self.http('PATCH', 'User/Restore', {'user_id': user_id})

    def authenticate_user(self, parameters=None):
        return self.http('POST', 'User/Authenticate', parameters)

    def _2fa_request_user(self, parameters=None):
        return self.http('POST', 'User/2FARequest', parameters)

    def _2fa_verify_user(self, parameters=None):
        return self.http('POST', 'User/2FAVerify', parameters)

    # Note Management
    def list_note(self, parameters=None):
        return self.http('GET', 'Note/List', parameters)

    def create_note(self, parameters=None):
        return self.http('POST', 'Note/Create', parameters)

    def delete_note(self, note_id):
        return self.http('DELETE', 'Note/Delete', {'note_id': note_id})

    # Password Reset
    def passwd_reset_user(self, parameters=None):
        return self.http('POST', 'User/PasswdReset', parameters)

    # Token Management
    def create_token_user(self, parameters=None):
        return self.http('POST', 'User/CreateToken', parameters)

    # OAuth Management
    def oauth_authenticate_user(self, parameters=None):
        return self.http('POST', 'User/OAuthAuthenticate', parameters)

    # Notification Management
    def list_notification(self, parameters=None):
        return self.http('GET', 'Notification/List', parameters)

    def create_notification(self, parameters=None):
        return self.http('POST', 'Notification/Create', parameters)

    def update_notification(self, parameters=None):
        return self.http('PATCH', 'Notification/Update', parameters)

    def delete_notification(self, notification_id):
        return self.http('DELETE', 'Notification/Delete', {'notification_id': notification_id})

    def restore_notification(self, notification_id):
        return self.http('POST', 'Notification/Restore', {'notification_id': notification_id})

    # Invoice Management
    def list_invoice(self, parameters=None):
        return self.http('GET', 'Invoice/List', parameters)

    def create_invoice(self, parameters=None):
        return self.http('POST', 'Invoice/Create', parameters)

    def update_invoice(self, parameters=None):
        return self.http('PATCH', 'Invoice/Update', parameters)

    def delete_invoice(self, parameters=None):
        return self.http('DELETE', 'Invoice/Delete', parameters)

    def reminder_invoice(self, parameters=None):
        return self.http('POST', 'Invoice/Reminder', parameters)

    # Category Management
    def list_category(self, parameters=None):
        return self.http('GET', 'Category/List', parameters)

    def create_category(self, parameters=None):
        return self.http('POST', 'Category/Create', parameters)

    def update_category(self, parameters=None):
        return self.http('PATCH', 'Category/Update', parameters)

    def delete_category(self, category_id):
        return self.http('DELETE', 'Category/Delete', {'category_id': category_id})

    def restore_category(self, category_id):
        return self.http('PATCH', 'Category/Restore', {'category_id': category_id})

    # Article Management
    def list_article(self, parameters=None):
        return self.http('GET', 'Article/List', parameters)

    def create_article(self, parameters=None):
        return self.http('POST', 'Article/Create', parameters)

    def update_article(self, parameters=None):
        return self.http('PATCH', 'Article/Update', parameters)

    def delete_article(self, article_id):
        return self.http('DELETE', 'Article/Delete', {'article_id': article_id})

    def restore_article(self, article_id):
        return self.http('PATCH', 'Article/Restore', {'article_id': article_id})

    # Pay Method Management
    def list_pay_method(self, parameters=None):
        return self.http('GET', 'PayMethod/List', parameters)

    def create_pay_method(self, parameters=None):
        return self.http('POST', 'PayMethod/Create', parameters)

    def verify_pay_method(self, parameters=None):
        return self.http('POST', 'PayMethod/Verify', parameters)

    def history_pay_method(self, parameters=None):
        return self.http('GET', 'PayMethod/History', parameters)

    def delete_pay_method(self, pay_method_id):
        return self.http('DELETE', 'PayMethod/Delete', {'pay_method_id': pay_method_id})

    # Payment Management
    def list_payment(self, parameters=None):
        return self.http('GET', 'Payment/List', parameters)

    def create_payment(self, parameters=None):
        return self.http('POST', 'Payment/Create', parameters)

    def delete_payment(self, parameters=None):
        return self.http('DELETE', 'Payment/Delete', parameters)

    # Pay Gateway Management
    def list_pay_gateway(self, parameters=None):
        return self.http('GET', 'PayGateway/List', parameters)

    def create_pay_gateway(self, parameters=None):
        return self.http('POST', 'PayGateway/Create', parameters)

    def update_pay_gateway(self, parameters=None):
        return self.http('PATCH', 'PayGateway/Update', parameters)

    def delete_pay_gateway(self, gateway_id):
        return self.http('DELETE', 'PayGateway/Delete', {'gateway_id': gateway_id})

    # Default Pay Method
    def set_default_pay_method(self, parameters=None):
        return self.http('PATCH', 'PayMethod/SetDefault', parameters)

    # Product Group Management
    def list_product_group(self, parameters=None):
        return self.http('GET', 'ProductGroup/List', parameters)

    def create_product_group(self, parameters=None):
        return self.http('POST', 'ProductGroup/Create', parameters)

    def update_product_group(self, parameters=None):
        return self.http('PATCH', 'ProductGroup/Update', parameters)

    def suspend_product_group(self, product_group_id):
        return self.http('PATCH', 'ProductGroup/Suspend', {'product_group_id': product_group_id})

    def delete_product_group(self, product_group_id):
        return self.http('DELETE', 'ProductGroup/Delete', {'product_group_id': product_group_id})

    def restore_product_group(self, product_group_id):
        return self.http('PATCH', 'ProductGroup/Restore', {'product_group_id': product_group_id})

    # Component Management
    def list_component(self, parameters=None):
        return self.http('GET', 'Component/List', parameters)

    def create_component(self, parameters=None):
        return self.http('POST', 'Component/Create', parameters)

    def update_component(self, parameters=None):
        return self.http('PATCH', 'Component/Update', parameters)

    def suspend_component(self, component_id):
        return self.http('PATCH', 'Component/Suspend', {'component_id': component_id})

    def delete_component(self, component_id):
        return self.http('DELETE', 'Component/Delete', {'component_id': component_id})

    def restore_component(self, component_id):
        return self.http('POST', 'Component/Restore', {'component_id': component_id})

    # Product Management
    def list_product(self, parameters=None):
        return self.http('GET', 'Product/List', parameters)

    def create_product(self, parameters=None):
        return self.http('POST', 'Product/Create', parameters)

    def update_product(self, parameters=None):
        return self.http('PATCH', 'Product/Update', parameters)

    def suspend_product(self, product_id):
        return self.http('PATCH', 'Product/Suspend', {'product_id': product_id})

    def delete_product(self, product_id):
        return self.http('DELETE', 'Product/Delete', {'product_id': product_id})

    def restore_product(self, product_id):
        return self.http('PATCH', 'Product/Restore', {'product_id': product_id})
# Coupon Management
    def list_coupon(self, parameters=None):
        return self.http('GET', 'Coupon/List', parameters)

    def create_coupon(self, parameters=None):
        return self.http('POST', 'Coupon/Create', parameters)

    def update_coupon(self, parameters=None):
        return self.http('PATCH', 'Coupon/Update', parameters)

    def delete_coupon(self, coupon_id):
        return self.http('DELETE', 'Coupon/Delete', {'coupon_id': coupon_id})
    
    # Dunning Rule Management
    def list_dunning_rule(self, parameters=None):
        return self.http('GET', 'DunningRule/List', parameters)

    def create_dunning_rule(self, parameters=None):
        return self.http('POST', 'DunningRule/Create', parameters)

    def update_dunning_rule(self, parameters=None):
        return self.http('PATCH', 'DunningRule/Update', parameters)

    def delete_dunning_rule(self, rule_id):
        return self.http('DELETE', 'DunningRule/Delete', {'rule_id': rule_id})
    
    # Reference Management
    def list_reference(self, reference_type):
        return self.http('GET', 'Reference/List', {'reference_type': reference_type})
    
    # Subscription Management
    def list_subscription(self, parameters=None):
        return self.http('GET','Subscription/List', parameters)
    
    def estimate_subscription(self, parameters=None):
        return self.http('GET','Subscription/Estimate', parameters)

    def create_subscription(self, parameters=None):
        return self.http('POST','Subscription/Create', parameters)
    
    def update_subscription(self, parameters=None):
        return self.http('POST','Subscription/Update', parameters)
    
    def change_product_subscription(self, parameters=None):
        return self.http('POST','Subscription/ChangeProduct', parameters)
    
    def suspend_subscription(self, subscription_id):
        return self.http('PATCH','Subscription/Suspend', {'subscription_id': subscription_id})
    
    def delete_subscription(self, subscription_id):
        return self.http('DELETE','Subscription/Delete', {'subscription_id': subscription_id})
    
    def report_usage_subscription(self, parameters=None):
        return self.http('PATCH','Subscription/ReportUsage', parameters)

    def restore_subscription(self, subscription_id):
        return self.http('PATCH', 'Subscription/Restore', {'subscription_id': subscription_id})

    # Offer Management
    def list_offer(self, parameters=None):
        return self.http('GET', 'Offer/List', parameters)
    
    # Update Autopay Subscription
    def update_auto_pay_subscription(self, parameters=None):
        return self.http('PATCH', 'Subscription/UpdateAutoPay', parameters)

    # Ticket Management
    def list_ticket(self, parameters=None):
        return self.http('GET', 'Ticket/List', parameters)

    def create_ticket(self, parameters=None):
        return self.http('POST', 'Ticket/Create', parameters)
