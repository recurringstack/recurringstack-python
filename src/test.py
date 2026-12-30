"""Read-only usage example for the RecurringStack Python client."""

import os
import sys

from recurringstack import ApiException, RecurringStack


REQUIRED_ENVIRONMENT = ("RS_API_KEY", "RS_USER_KEY", "RS_BRAND_ID")


def main() -> int:
    missing = [
        name for name in REQUIRED_ENVIRONMENT if not os.environ.get(name)
    ]
    if missing:
        print(
            "Set these environment variables before running this example: "
            + ", ".join(missing),
            file=sys.stderr,
        )
        return 2

    try:
        client = RecurringStack(
            key=os.environ["RS_API_KEY"],
            user_key=os.environ["RS_USER_KEY"],
            brand_id=os.environ["RS_BRAND_ID"],
            response_format="json",
            response_type="clean",
        )
        accounts = client.listAccount({"results_per_page": "10"})
    except ApiException as error:
        print(
            "RecurringStack request failed: "
            + error.get_exception_message(),
            file=sys.stderr,
        )
        return 1

    print(accounts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
