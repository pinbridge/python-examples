"""Inspect billing status and rate-meter capacity.

The API and the SDK only read billing. Plans, payment details and invoices are managed on the
Billing page of the PinBridge web app (https://app.pinbridge.io).
"""

from __future__ import annotations

from _common import (
    account_label,
    login_with_env,
    make_sync_client,
    resolve_account,
    run_sync_example,
)


def main() -> int:
    with make_sync_client() as client:
        login_with_env(client)

        status = client.billing.status()

        print(f"Current plan: {status.plan.value}")
        print(f"Billing status: {status.billing_status.value}")
        print(f"Calls used this month: {status.calls_used}/{status.quota_calls_monthly}")

        try:
            account = resolve_account(client)
        except RuntimeError as exc:
            print(f"Skipping rate-meter lookup: {exc}")
            account = None

        if account is not None:
            meter = client.rate_meter.get(account.id)
            print(f"Rate meter account: {account_label(account)}")
            print(
                "Account tokens: "
                f"{meter.account.tokens_available:.2f}/{meter.account.capacity:.2f}"
            )
            print(
                "Global tokens: "
                f"{meter.global_.tokens_available:.2f}/{meter.global_.capacity:.2f}"
            )

    return 0


if __name__ == "__main__":
    run_sync_example(main)
