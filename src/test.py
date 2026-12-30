"""Basic usage example for the RecurringStack Python client."""

from recurringstack import ApiException, RecurringStack


def main():

    # RecurringStack API credentials
    client = RecurringStack(
        key="your-api-key",
        user_key="your-user-key",
        brand_id="your-brand-id",
        response_format="json",
        response_type="clean"
    )

    try:
        # Retrieve customer accounts
        accounts = client.listAccount({
            "results_per_page": "10"
        })

        print(accounts)

    except ApiException as error:
        print(
            "RecurringStack request failed: "
            + error.get_exception_message()
        )


if __name__ == "__main__":
    main()