"""Generated RecurringStack API endpoint methods. Do not edit by hand.

"""

from typing import Any, Mapping, Optional

from ._client import _ApiClient


class RecurringStack(_ApiClient):
    """Authenticated client with one method for each documented endpoint."""

    def listWebhook(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List webhook subscriptions
        Optional parameters: webhook_id, event_type"""
        return self._http(
            'GET',
            'Webhook/List',
            parameters if parameters is not None else {}
        )

    def createWebhook(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a Webhook Subscription
        Required parameters: callback_url
        Optional parameters: event_type, secret"""
        return self._http(
            'POST',
            'Webhook/Create',
            parameters if parameters is not None else {}
        )

    def updateWebhook(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update a Webhook Subscription
        Required parameters: webhook_id, callback_url
        Optional parameters: event_type, secret"""
        return self._http(
            'PATCH',
            'Webhook/Update',
            parameters if parameters is not None else {}
        )

    def deleteWebhook(self, webhook_id: Any) -> Any:
        """Delete a Webhook Subscription
        Required parameters: webhook_id"""
        return self._http(
            'DELETE',
            'Webhook/Delete',
            {'webhook_id': webhook_id}
        )

    def listTransaction(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """All transactions (except 'List') are recorded in the transaction history. You can search
        the transaction history to find information on previous transactions.
        Optional parameters: transaction_id, customer_account_id, subscription_id, invoice_id,
    user_id, api_category, api_service, ip_address"""
        return self._http(
            'GET',
            'Transaction/List',
            parameters if parameters is not None else {}
        )

    def listTicket(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List and search for one or multiple support tickets.
        Optional parameters: ticket_id, friendly_ticket_id, direction, working_status,
    customer_account_id, subscription_id"""
        return self._http(
            'GET',
            'Ticket/List',
            parameters if parameters is not None else {}
        )

    def createTicket(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new ticket or create a new message on an existing ticket.
        Required parameters: type, message
        Optional parameters: ticket_id, attachments, subject, direction, department,
    customer_account_id, customer_user_id, subscription_id, guest_email"""
        return self._http(
            'POST',
            'Ticket/Create',
            parameters if parameters is not None else {}
        )

    def updateTicket(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing ticket, including the ticket status.
        Required parameters: ticket_id
        Optional parameters: subject, working_status, department, customer_account_id,
    subscription_id"""
        return self._http(
            'PATCH',
            'Ticket/Update',
            parameters if parameters is not None else {}
        )

    def mergeTicket(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Merge one ticket with another ticket. Messages from both tickets will be maintained
        while the subject of the original ticket (ticket_id) will be maintained.
        Required parameters: ticket_id, merge_ticket_id"""
        return self._http(
            'PATCH',
            'Ticket/Merge',
            parameters if parameters is not None else {}
        )

    def deleteTicket(self, ticket_id: Any) -> Any:
        """Delete a support ticket.
        Required parameters: ticket_id"""
        return self._http(
            'DELETE',
            'Ticket/Delete',
            {'ticket_id': ticket_id}
        )

    def listSubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List existing subscriptions. Maximum resuts is 100 subscriptions.
        Optional parameters: subscription_id, customer_account_id, status, custom_field_1,
    custom_field_2"""
        return self._http(
            'GET',
            'Subscription/List',
            parameters if parameters is not None else {}
        )

    def estimateSubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Estimate the cost of creating a new subscription for a customer. This endpoint allows
        you to calculate and optionally display the up-front and future cost of a subscription
        to a customer.
        Required parameters: customer_account_id, product_id
        Optional parameters: attached_components, coupon_code, pay_method_id,
    override_initial_billing"""
        return self._http(
            'GET',
            'Subscription/Estimate',
            parameters if parameters is not None else {}
        )

    def createSubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new subscription for a customer. <br><br>When creating a subscription, you must
        specify a product (product_id) and a customer (customer_account_id). One or more
        components can be attached to the subscription at the time of it's creation or you can
        attach components at any time in the future.
        Required parameters: customer_account_id, product_id, override_initial_billing, auto_pay
        Optional parameters: attached_components, coupon_code, pay_method_id, payment_gateway,
    payment_transaction_id, custom_field_1, custom_field_2, VAR1, VAR2, VAR3, VAR4,
    VAR5, VAR6, VAR7, VAR8, VAR9, VAR10"""
        return self._http(
            'POST',
            'Subscription/Create',
            parameters if parameters is not None else {}
        )

    def updateSubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing subscription.<br><br>Changes made to a subscription will take effect
        immediately. If changes are made before the billing cycle renewal date the next payment
        will be calculated using the updated data (after the change), not the old data (before
        the change).
        Required parameters: subscription_id, customer_account_id, auto_pay
        Optional parameters: attached_components, coupon_code, payment_transaction_id,
    renewal_date, pay_method_id, custom_field_1, custom_field_2, VAR1, VAR2, VAR3, VAR4,
    VAR5, VAR6, VAR7, VAR8, VAR9, VAR10"""
        return self._http(
            'PATCH',
            'Subscription/Update',
            parameters if parameters is not None else {}
        )

    def changeProductSubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Change the product associated with an existing subscription.
        Required parameters: subscription_id, customer_account_id, product_id
        Optional parameters: remove_components, remove_coupons"""
        return self._http(
            'POST',
            'Subscription/ChangeProduct',
            parameters if parameters is not None else {}
        )

    def suspendSubscription(self, subscription_id: Any) -> Any:
        """Place a active subscription in a suspended state.
        Required parameters: subscription_id"""
        return self._http(
            'PATCH',
            'Subscription/Suspend',
            {'subscription_id': subscription_id}
        )

    def deleteSubscription(self, subscription_id: Any) -> Any:
        """Cancel/delete a subscription.
        Required parameters: subscription_id"""
        return self._http(
            'DELETE',
            'Subscription/Delete',
            {'subscription_id': subscription_id}
        )

    def createSubscriptionUsage(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """This service creates a new usage event for a component already attached to a
        subscription. You may report either metered or prepaid usage as needed. If your system
        generates usage events at very high frequency (hundreds per hour or more), it’s best to
        aggregate them on your side and report in periodic batches—such as daily—to avoid
        hitting API throttling limits.
        Required parameters: subscription_id, customer_account_id, component_id, units,
    expression_type"""
        return self._http(
            'POST',
            'SubscriptionUsage/Create',
            parameters if parameters is not None else {}
        )

    def pauseSubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Temporarily pauses billing for a set number of billing cycles without canceling the
        subscription. The pause takes effect on the next renewal date, so there are no mid-cycle
        adjustments. Billing resumes automatically when the pause period ends, and the
        subscription can also be restored manually at any time.
        Required parameters: subscription_id, customer_account_id
        Optional parameters: pause_reason, pause_billing_cycles"""
        return self._http(
            'PATCH',
            'Subscription/Pause',
            parameters if parameters is not None else {}
        )

    def listSubscriptionUsage(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """This service returns all usage events recorded for a component attached to one or more
        subscriptions. You can use this endpoint to review historical metered usage, audit
        consumption patterns, or feed usage data into reporting and analytics systems. Results
        may include usage events from one or more subscriptions depending on your query
        parameters.
        Optional parameters: usage_record_id, subscription_id, customer_account_id,
    custom_field_1, custom_field_2, status"""
        return self._http(
            'GET',
            'SubscriptionUsage/List',
            parameters if parameters is not None else {}
        )

    def deleteSubscriptionUsage(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """This service removes a previously created usage event from a subscription’s component.
        Deleting an event is useful when correcting over‑reported usage, reversing accidental
        submissions, or maintaining accurate metered/prepaid consumption totals. Only the
        specified usage event is removed; all other usage history remains intact.
        Optional parameters: usage_record_id, customer_account_id, subscription_id"""
        return self._http(
            'DELETE',
            'SubscriptionUsage/Delete',
            parameters if parameters is not None else {}
        )

    def restoreSubscription(self, subscription_id: Any) -> Any:
        """If you suspended, paused, or scheduled a pause for a subscription you can utilize this
        service to restore it.<br><br>RecurringStack™ may also suspend a subscription in
        accordance with your dunning rules (usually when a customer has unpaid invoices), this
        service may be used to override tsuspensions of this type as well.
        Required parameters: subscription_id"""
        return self._http(
            'PATCH',
            'Subscription/Restore',
            {'subscription_id': subscription_id}
        )

    def updateAutoPaySubscription(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update the auto pay status and pay method for a subscription.
        Required parameters: subscription_id, customer_account_id, auto_pay
        Optional parameters: pay_method_id"""
        return self._http(
            'PATCH',
            'Subscription/UpdateAutoPay',
            parameters if parameters is not None else {}
        )

    def listSubscriptionEvent(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Find events connected to a subscrption.
        Required parameters: subscription_id, customer_account_id
        Optional parameters: event_id, custom_field_1, custom_field_2, status"""
        return self._http(
            'GET',
            'SubscriptionEvent/List',
            parameters if parameters is not None else {}
        )

    def createSubscriptionEvent(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new subscription event.    Events can record actions that take place outside of
        normal subscription billing but are connected to the subscription. For example, a pre-
        cooked food service may record an event each time it ships a new food box to a customer.
        Required parameters: subscription_id, customer_account_id, event_type, name, description
        Optional parameters: custom_field_1, custom_field_2"""
        return self._http(
            'POST',
            'SubscriptionEvent/Create',
            parameters if parameters is not None else {}
        )

    def deleteSubscriptionEvent(self, event_id: Any) -> Any:
        """Delete an event connect to a subscription
        Required parameters: event_id"""
        return self._http(
            'DELETE',
            'SubscriptionEvent/Delete',
            {'event_id': event_id}
        )

    def listReference(self, reference_type: Any) -> Any:
        """Utilize the reference endpoint to find reference data needed for other API services.
        Required parameters: reference_type"""
        return self._http(
            'GET',
            'Reference/List',
            {'reference_type': reference_type}
        )

    def listProductGroup(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List product groups for a brand.
        Optional parameters: product_group_id"""
        return self._http(
            'GET',
            'ProductGroup/List',
            parameters if parameters is not None else {}
        )

    def createProductGroup(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create and associate a new product group for a brand.
        Required parameters: name, description
        Optional parameters: action_url, VAR1, VAR2, VAR3, VAR4, VAR5, VAR6, VAR7, VAR8, VAR9,
    VAR10"""
        return self._http(
            'POST',
            'ProductGroup/Create',
            parameters if parameters is not None else {}
        )

    def updateProductGroup(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing product group.
        Required parameters: product_group_id
        Optional parameters: name, description, action_url, VAR1, VAR2, VAR3, VAR4, VAR5, VAR6,
    VAR7, VAR8, VAR9, VAR10"""
        return self._http(
            'PATCH',
            'ProductGroup/Update',
            parameters if parameters is not None else {}
        )

    def suspendProductGroup(self, product_group_id: Any) -> Any:
        """Temporarily suspend a product group.
        Required parameters: product_group_id"""
        return self._http(
            'PATCH',
            'ProductGroup/Suspend',
            {'product_group_id': product_group_id}
        )

    def deleteProductGroup(self, product_group_id: Any) -> Any:
        """Utilize this service to delete an existing product group.
        Required parameters: product_group_id"""
        return self._http(
            'DELETE',
            'ProductGroup/Delete',
            {'product_group_id': product_group_id}
        )

    def restoreProductGroup(self, product_group_id: Any) -> Any:
        """Restore a product group from suspended or deleted status.
        Required parameters: product_group_id"""
        return self._http(
            'PATCH',
            'ProductGroup/Restore',
            {'product_group_id': product_group_id}
        )

    def listComponent(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all components or all components nested under the specified 'product_group_id'. If
        no 'product_group_id' is provided then all components nested under the 'brand_id' will
        be returned. To retrieve a specific componet provide the 'component_id'. Max results
        300.
        Optional parameters: component_id, product_group_id, custom_field_1, custom_field_2"""
        return self._http(
            'GET',
            'Component/List',
            parameters if parameters is not None else {}
        )

    def createComponent(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new components. Components are like add-on's for an exsiting product. A
        customer subscribed to a product will have the ability to add components from the
        product group of the subscribed product. Components allow you to track usage, charge for
        additional services, and more. There are three types of components:
        <b>TRADITIONAL</b>: A traditional add-on that has a set price ('unit_price') and is
        billed on a recurring basis with the subscription (eg. server backup service for
        X/month).    <b>METERED</b>: Great for services where the amount changes during the
        billing cycle and resets to zero at the beginning of the next cycle. (e.g. data used for
        IoT or cloud storage space). You can use the 'Subscription/ReportUsage' API to update
        the current usage amount at anytime.     <b>QUANTITATIVE</b>: Recurring quantity-based
        components are used to bill for the number of some unit (e.g. IP addresses; SaaS users;
        or software licenses). Additional units can be added to the subscription at anytime (eg.
        customer wishes to add IP address to hosting package).
        Required parameters: component_type, product_group_id, name, description, unit_price,
    taxable
        Optional parameters: starting_quantity, maximum_units, setup_fee, custom_field_1,
    custom_field_2"""
        return self._http(
            'POST',
            'Component/Create',
            parameters if parameters is not None else {}
        )

    def updateComponent(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing component.
        Required parameters: component_id, component_type, product_group_id, name, description,
    unit_price, taxable
        Optional parameters: starting_quantity, maximum_units, setup_fee, custom_field_1,
    custom_field_2"""
        return self._http(
            'PATCH',
            'Component/Update',
            parameters if parameters is not None else {}
        )

    def suspendComponent(self, component_id: Any) -> Any:
        """Suspend a component.    When a component is suspended it will not be available for
        adding to a customers active subscription but will continue to be billed for customers
        already utilizing the component.
        Required parameters: component_id"""
        return self._http(
            'PATCH',
            'Component/Suspend',
            {'component_id': component_id}
        )

    def deleteComponent(self, component_id: Any) -> Any:
        """Delete a component.    Deleteting a component makes it unavailable to existing
        subscriptions and new subscriptions.
        Required parameters: component_id"""
        return self._http(
            'DELETE',
            'Component/Delete',
            {'component_id': component_id}
        )

    def restoreComponent(self, component_id: Any) -> Any:
        """Restore a component.    Restore a component from suspend (2) or deletion (3). Components
        can be restored for up to 90 days.
        Required parameters: component_id"""
        return self._http(
            'POST',
            'Component/Restore',
            {'component_id': component_id}
        )

    def listProduct(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Search products for a brand. Provide a 'product_id' to find a specific product
        (including a deleted one).
        Optional parameters: product_id, product_group_id, custom_field_1, custom_field_2"""
        return self._http(
            'GET',
            'Product/List',
            parameters if parameters is not None else {}
        )

    def createProduct(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a product.
        Required parameters: product_group_id, name, description, expiration_interval,
    setup_fee, recurring_price, trial, auto_pay_discount, prompt_for_variables,
    tax_exempt
        Optional parameters: trial_interval, trial_price, auto_pay_discount_amount, allow_pause,
    custom_field_1, custom_field_2"""
        return self._http(
            'POST',
            'Product/Create',
            parameters if parameters is not None else {}
        )

    def updateProduct(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update a product.
        Required parameters: product_id, name, description, expiration_interval, setup_fee,
    recurring_price, trial, auto_pay_discount, prompt_for_variables, tax_exempt
        Optional parameters: trial_interval, trial_price, auto_pay_discount_amount, allow_pause,
    custom_field_1, custom_field_2"""
        return self._http(
            'PATCH',
            'Product/Update',
            parameters if parameters is not None else {}
        )

    def suspendProduct(self, product_id: Any) -> Any:
        """Suspend a product.    A product placed in suspend cannot be part of a new subscription.
        Existing subscriptions will continue to be billed for the product. To remove the product
        from existing subscriptions use 'Product/Delete' instead.
        Required parameters: product_id"""
        return self._http(
            'PATCH',
            'Product/Suspend',
            {'product_id': product_id}
        )

    def deleteProduct(self, product_id: Any) -> Any:
        """Delete a product.    Deleting a product make it unavailable for new subscribcriptions
        and removes it from existing subscriptions. Although products can be restored up to 90
        days later it will no longer be attached to subscriptions it was linked with before
        deletion.
        Required parameters: product_id"""
        return self._http(
            'DELETE',
            'Product/Delete',
            {'product_id': product_id}
        )

    def restoreProduct(self, product_id: Any) -> Any:
        """Restore a product.    You can restore a product from suspended (2) or deleted (3) status
        for up to 90 days.
        Required parameters: product_id"""
        return self._http(
            'PATCH',
            'Product/Restore',
            {'product_id': product_id}
        )

    def listCoupon(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List coupons connected to a product group or for the entire brand. To list a specific
        coupon provide a 'coupon_id'.
        Optional parameters: coupon_id, product_group_id"""
        return self._http(
            'GET',
            'Coupon/List',
            parameters if parameters is not None else {}
        )

    def createCoupon(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new coupon and assign it to specific products. All coupons must be assigned to
        a product group, meaning they will only work with products from that group.
        Required parameters: product_group_id, name, description, coupon_code, coupon_type,
    coupon_duration, discount_amount, expiration_date, expiration_time, stackable
        Optional parameters: restricted_products, max_use"""
        return self._http(
            'POST',
            'Coupon/Create',
            parameters if parameters is not None else {}
        )

    def updateCoupon(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing coupon.
        Required parameters: coupon_id, product_group_id, name, description, coupon_code,
    coupon_type, coupon_duration, discount_amount, expiration_date, expiration_time,
    stackable
        Optional parameters: restricted_products, max_use"""
        return self._http(
            'PATCH',
            'Coupon/Update',
            parameters if parameters is not None else {}
        )

    def deleteCoupon(self, coupon_id: Any) -> Any:
        """Delete a coupon.
        Required parameters: coupon_id"""
        return self._http(
            'DELETE',
            'Coupon/Delete',
            {'coupon_id': coupon_id}
        )

    def createOffer(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create an offer containtaing at least one product and unlimited components. This service
        will return a 'checkout_url' where you can direct your customer to purchase the offer.
        Required parameters: name, description, product_id, success_url
        Optional parameters: attached_components, cancel_url, failure_url"""
        return self._http(
            'POST',
            'Offer/Create',
            parameters if parameters is not None else {}
        )

    def updateOffer(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an exsting product offer.
        Required parameters: offer_id, name, description, product_id, success_url
        Optional parameters: attached_components, cancel_url, failure_url"""
        return self._http(
            'PATCH',
            'Offer/Update',
            parameters if parameters is not None else {}
        )

    def deleteOffer(self, offer_id: Any) -> Any:
        """Delete an existing product offer.
        Required parameters: offer_id"""
        return self._http(
            'DELETE',
            'Offer/Delete',
            {'offer_id': offer_id}
        )

    def listOffer(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List one or more offers connected to the brand.
        Optional parameters: offer_id, product_id, component_id, status"""
        return self._http(
            'GET',
            'Offer/List',
            parameters if parameters is not None else {}
        )

    def listDunningRule(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all dunning rules for one or more product groups.
        Optional parameters: product_group_id"""
        return self._http(
            'GET',
            'DunningRule/List',
            parameters if parameters is not None else {}
        )

    def createDunningRule(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Dunning rules determine when a subscription is suspended or deleted based on the status
        of past-due invoices linked to the subscription. In the absence of custom rules, the
        system applies a 90-day fail-safe recovery cycle that transitions to Grace Period at 30
        days, Suspension at 60 days, and Cancellation at 90 days.
        Required parameters: product_group_id, name, description, overdue_days, overdue_amount,
    enforcement_action
        Optional parameters: post_url"""
        return self._http(
            'POST',
            'DunningRule/Create',
            parameters if parameters is not None else {}
        )

    def updateDunningRule(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing dunning rule.
        Required parameters: rule_id, product_group_id, name, description, overdue_days,
    overdue_amount, enforcement_action
        Optional parameters: post_url"""
        return self._http(
            'PATCH',
            'DunningRule/Update',
            parameters if parameters is not None else {}
        )

    def deleteDunningRule(self, rule_id: Any) -> Any:
        """Deletes an pre-existing dunning rule.
        Required parameters: rule_id"""
        return self._http(
            'DELETE',
            'DunningRule/Delete',
            {'rule_id': rule_id}
        )

    def listPayMethod(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Get a list or search for a specific payment method on a customer account. Max results
        300.
        Optional parameters: pay_method_id, customer_account_id"""
        return self._http(
            'GET',
            'PayMethod/List',
            parameters if parameters is not None else {}
        )

    def createPayMethod(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """This endpoint initiates the creation of a new payment asset (Credit Card or Bank
        Account) within a customer's Wallet. It generates a secure, hosted Wallet Session link,
        providing a PCI-compliant environment for your customers to enter their sensitive
        details.
        Required parameters: customer_account_id, gateway_id, type, success_url,
    require_verification
        Optional parameters: cancel_url, failure_url, custom_field_1, custom_field_2"""
        return self._http(
            'POST',
            'PayMethod/Create',
            parameters if parameters is not None else {}
        )

    def verifyPayMethod(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Utilize this endpoint to verify a payment method.
        Required parameters: pay_method_id
        Optional parameters: micro_charge_amount, force_verification"""
        return self._http(
            'POST',
            'PayMethod/Verify',
            parameters if parameters is not None else {}
        )

    def deletePayMethod(self, pay_method_id: Any) -> Any:
        """Delete a pay method from an account. The pay method will be unassociated with any
        existing associated subscriptions.
        Required parameters: pay_method_id"""
        return self._http(
            'DELETE',
            'PayMethod/Delete',
            {'pay_method_id': pay_method_id}
        )

    def setDefaultPayGateway(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Sets (or removes) a payment gateway as the brand's default gateway for credit card
        and/or ACH/bank-account transactions. This is a toggle — if the specified gateway is
        already the default for a given type, calling SetDefault again clears it instead of re-
        setting it.
        Required parameters: gateway_id
        Optional parameters: default_cc_gateway, default_ach_gateway"""
        return self._http(
            'PATCH',
            'PayGateway/SetDefault',
            parameters if parameters is not None else {}
        )

    def listPayment(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List payments connected to a customer account, invoice, or subscription.
        Optional parameters: payment_id, invoice_id, customer_account_id, pay_method_id,
    subscription_id, payment_transaction_id, status"""
        return self._http(
            'GET',
            'Payment/List',
            parameters if parameters is not None else {}
        )

    def createPayment(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Post a payment to an existing invoice using a pay method on the customers account or
        using 'Cash' or other form of third party pay method.
        Required parameters: customer_account_id, apply_to_prepaid_balance, override_billing,
    amount
        Optional parameters: invoice_id, pay_method_id, payment_gateway, payment_transaction_id"""
        return self._http(
            'POST',
            'Payment/Create',
            parameters if parameters is not None else {}
        )

    def deletePayment(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Delete an existing payment. If the payment was processed with a real time gateway,
        RecurringStack™ will attempt to refund the payment using the same gatway.
        Required parameters: payment_id, customer_account_id, invoice_id"""
        return self._http(
            'DELETE',
            'Payment/Delete',
            parameters if parameters is not None else {}
        )

    def listPayGateway(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all of your previously connected real-time payment gateways associated with the
        brand. This service will also list all payment gateways supported by RecurringStack™
        along with their required credentials (leave 'gateway_id' parameter empty).
        Optional parameters: gateway_id, gateway_provider"""
        return self._http(
            'GET',
            'PayGateway/List',
            parameters if parameters is not None else {}
        )

    def createPayGateway(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create or link a new payment gateway to process real-time payments.
        Required parameters: name, gateway_provider, credentials_1
        Optional parameters: credentials_2, credentials_3, default_cc_gateway,
    default_ach_gateway"""
        return self._http(
            'POST',
            'PayGateway/Create',
            parameters if parameters is not None else {}
        )

    def updatePayGateway(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update a previously linked payment gateway and/or set it as the brands default credit
        card or ACH real-time processing gateway.
        Required parameters: gateway_id, name, credentials_1
        Optional parameters: credentials_2, credentials_3"""
        return self._http(
            'PATCH',
            'PayGateway/Update',
            parameters if parameters is not None else {}
        )

    def deletePayGateway(self, gateway_id: Any) -> Any:
        """Delete an existing payment gateway. If the pay gateway is currently the default for the
        brand, the brand will be left without a default gateway for payment processing.
        Required parameters: gateway_id"""
        return self._http(
            'DELETE',
            'PayGateway/Delete',
            {'gateway_id': gateway_id}
        )

    def setDefaultPayMethod(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Set or unset a payment method as default on a customer account. If the payment method is
        already the defualt for the account, calling this service will remove it. Likewise, if
        the payment method is currently <i>not</i> the default payment method this service will
        set it as default. <br><br>Default payment methods are utilized for automated recurring
        subscription billing / invoice payment when 'auto_renew' is set to Y on the
        subscription.
        Required parameters: pay_method_id, customer_account_id, type"""
        return self._http(
            'PATCH',
            'PayMethod/SetDefault',
            parameters if parameters is not None else {}
        )

    def listMarketingCampaign(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List or search for one or more marketing campaigns.
        Optional parameters: campaign_id"""
        return self._http(
            'GET',
            'MarketingCampaign/List',
            parameters if parameters is not None else {}
        )

    def createMarketingCampaign(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new email marketing campaign with html or text contents.
        Required parameters: name, subject, html_content, from_email"""
        return self._http(
            'POST',
            'MarketingCampaign/Create',
            parameters if parameters is not None else {}
        )

    def updateMarketingCampaign(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update the details of an existing email marketing campaign.
        Required parameters: campaign_id, name, subject, html_content, from_email"""
        return self._http(
            'PATCH',
            'MarketingCampaign/Update',
            parameters if parameters is not None else {}
        )

    def suspendMarketingCampaign(self, campaign_id: Any) -> Any:
        """Suspend an existing marketing campaign. This action won't pause any scheduled jobs but
        will prevent new jobs from being created.
        Required parameters: campaign_id"""
        return self._http(
            'PATCH',
            'MarketingCampaign/Suspend',
            {'campaign_id': campaign_id}
        )

    def deleteMarketingCampaign(self, campaign_id: Any) -> Any:
        """Delete an existing marketing campaign.
        Required parameters: campaign_id"""
        return self._http(
            'DELETE',
            'MarketingCampaign/Delete',
            {'campaign_id': campaign_id}
        )

    def listMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List or search for one or more mailing list. This service will not return the contacts,
        use 'ListContacts' instead.
        Optional parameters: list_id"""
        return self._http(
            'GET',
            'MarketingList/List',
            parameters if parameters is not None else {}
        )

    def createContactMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Add one or multiple contacts to an existing mailing list.
        Required parameters: list_id, contacts"""
        return self._http(
            'POST',
            'MarketingList/CreateContact',
            parameters if parameters is not None else {}
        )

    def updateContactMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update one or more existing contacts on a mailing list.
        Required parameters: list_id, contacts"""
        return self._http(
            'PATCH',
            'MarketingList/UpdateContact',
            parameters if parameters is not None else {}
        )

    def listContactMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List or search for one or more contacts on a mailing list.
        Required parameters: list_id
        Optional parameters: contact_id, email_address"""
        return self._http(
            'GET',
            'MarketingList/ListContact',
            parameters if parameters is not None else {}
        )

    def deleteContactMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Delete an existing contact on a mailing list.
        Required parameters: list_id, contact_id"""
        return self._http(
            'DELETE',
            'MarketingList/DeleteContact',
            parameters if parameters is not None else {}
        )

    def listMarketingJob(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List or search for one or more marketing jobs.
        Optional parameters: job_id, campaign_id, lost_id"""
        return self._http(
            'GET',
            'MarketingJob/List',
            parameters if parameters is not None else {}
        )

    def createMarketingJob(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create and schedule an email campaign to be sent to one of your mailing list.
        Required parameters: campaign_id, list_id, send_at"""
        return self._http(
            'POST',
            'MarketingJob/Create',
            parameters if parameters is not None else {}
        )

    def suspendMarketingJob(self, job_id: Any) -> Any:
        """Suspend or pause an existing email marketing job.
        Required parameters: job_id"""
        return self._http(
            'PATCH',
            'MarketingJob/Suspend',
            {'job_id': job_id}
        )

    def deleteMarketingJob(self, job_id: Any) -> Any:
        """Delete an existing email marketing job
        Required parameters: job_id"""
        return self._http(
            'DELETE',
            'MarketingJob/Delete',
            {'job_id': job_id}
        )

    def restoreMarketingJob(self, job_id: Any) -> Any:
        """Restore a email marketing job from suspended or deleted.
        Required parameters: job_id"""
        return self._http(
            'PATCH',
            'MarketingJob/Restore',
            {'job_id': job_id}
        )

    def createMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new email marketing list.
        Required parameters: name
        Optional parameters: description"""
        return self._http(
            'POST',
            'MarketingList/Create',
            parameters if parameters is not None else {}
        )

    def updateMarketingList(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update the details of an existing marketing list. Do not use this service to edit the
        contacts on your marketing list.
        Required parameters: list_id, name
        Optional parameters: description"""
        return self._http(
            'PATCH',
            'MarketingList/Update',
            parameters if parameters is not None else {}
        )

    def deleteMarketingList(self, list_id: Any) -> Any:
        """Delete an existing marketing list.
        Required parameters: list_id"""
        return self._http(
            'DELETE',
            'MarketingList/Delete',
            {'list_id': list_id}
        )

    def listCategory(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all category's in a brands knowledgeable library.
        Optional parameters: category_id, category_type, parent_category_id, name,
    show_sub_categories"""
        return self._http(
            'GET',
            'Category/List',
            parameters if parameters is not None else {}
        )

    def createCategory(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a primary or sub category in the knowledgebase library.
        Required parameters: name, category_type, visibility
        Optional parameters: summary, parent_category_id"""
        return self._http(
            'POST',
            'Category/Create',
            parameters if parameters is not None else {}
        )

    def updateCategory(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update a category.
        Required parameters: category_id, name, category_type, visibility
        Optional parameters: summary, parent_category_id"""
        return self._http(
            'PATCH',
            'Category/Update',
            parameters if parameters is not None else {}
        )

    def deleteCategory(self, category_id: Any) -> Any:
        """Delete a category.
        Required parameters: category_id"""
        return self._http(
            'DELETE',
            'Category/Delete',
            {'category_id': category_id}
        )

    def restoreCategory(self, category_id: Any) -> Any:
        """Restore a category from deleted.
        Required parameters: category_id"""
        return self._http(
            'PATCH',
            'Category/Restore',
            {'category_id': category_id}
        )

    def listArticle(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List one or more library articles using the specified search criteria.
        Optional parameters: article_id, category_id, tags"""
        return self._http(
            'GET',
            'Article/List',
            parameters if parameters is not None else {}
        )

    def createArticle(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new article in the library under a category or sub category.
        Required parameters: category_id, title, contents, tags, visibility
        Optional parameters: summary"""
        return self._http(
            'POST',
            'Article/Create',
            parameters if parameters is not None else {}
        )

    def updateArticle(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing library article.
        Required parameters: article_id, category_id, title, contents, tags, visibility
        Optional parameters: summary"""
        return self._http(
            'PATCH',
            'Article/Update',
            parameters if parameters is not None else {}
        )

    def deleteArticle(self, article_id: Any) -> Any:
        """Delete a library artcile.
        Required parameters: article_id"""
        return self._http(
            'DELETE',
            'Article/Delete',
            {'article_id': article_id}
        )

    def restoreArticle(self, article_id: Any) -> Any:
        """Restore a library article that's been previously deleted.
        Required parameters: article_id"""
        return self._http(
            'PATCH',
            'Article/Restore',
            {'article_id': article_id}
        )

    def listInvoice(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all invoices connected to a specific brand or provide any of the search criteria to
        narrow your results. The maximum number of returned results is 50. If a
        'customer_account_id' or 'subscription_id' are provided a maximum of 400 results is
        returned.
        Optional parameters: invoice_id, customer_account_id, subscription_id, status,
    custom_field_1, custom_field_2"""
        return self._http(
            'GET',
            'Invoice/List',
            parameters if parameters is not None else {}
        )

    def createInvoice(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a manual invoice. This service allows you to send invoices to customers for
        services outside of any subscription.
        Required parameters: customer_account_id, attached_items, due_date
        Optional parameters: custom_field_1, custom_field_2"""
        return self._http(
            'POST',
            'Invoice/Create',
            parameters if parameters is not None else {}
        )

    def updateInvoice(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing invoice.
        Required parameters: invoice_id, customer_account_id, due_date
        Optional parameters: attached_items"""
        return self._http(
            'PATCH',
            'Invoice/Update',
            parameters if parameters is not None else {}
        )

    def deleteInvoice(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Delete a previously created invoice. This function works for invoices automatically
        generated for subscriptions and manual created invoices.
        Required parameters: invoice_id, customer_account_id"""
        return self._http(
            'DELETE',
            'Invoice/Delete',
            parameters if parameters is not None else {}
        )

    def reminderInvoice(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Send the 'Invoice/Reminder' notification to a customer.
        Required parameters: customer_account_id, invoice_id
        Optional parameters: bypass_overdue"""
        return self._http(
            'POST',
            'Invoice/Reminder',
            parameters if parameters is not None else {}
        )

    def listNotification(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Use this service to list and search for email notifications.
        Optional parameters: notification_id, notification_event"""
        return self._http(
            'GET',
            'Notification/List',
            parameters if parameters is not None else {}
        )

    def createNotification(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create and customize a new email notification. Notifications can be triggered for select
        events on the RecurringStack™ platform. You can choose to send a customized notification
        to yourself (the brand) and/or the customer.<br><br>Until and unless a notification is
        setup you or your customers will not receive any emails from the RecurringStack™
        platform during the normal course of business.
        Required parameters: notification_type, notification_event, subject, html, from_email,
    default_notify
        Optional parameters: default_notify_email"""
        return self._http(
            'POST',
            'Notification/Create',
            parameters if parameters is not None else {}
        )

    def updateNotification(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing email notification template.
        Required parameters: notification_id, notification_type, from_email, subject, html,
    default_notify
        Optional parameters: notification_event, default_notify_email"""
        return self._http(
            'PATCH',
            'Notification/Update',
            parameters if parameters is not None else {}
        )

    def deleteNotification(self, notification_id: Any) -> Any:
        """Delete an existing email notification.
        Required parameters: notification_id"""
        return self._http(
            'DELETE',
            'Notification/Delete',
            {'notification_id': notification_id}
        )

    def restoreNotification(self, notification_id: Any) -> Any:
        """Restore a previously deleted notification.<br><br>This service will be unable to restore
        a notification if one of the same type already exists.
        Required parameters: notification_id"""
        return self._http(
            'POST',
            'Notification/Restore',
            {'notification_id': notification_id}
        )

    def listAccount(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all customer accounts connected to a specific brand or provide any of the search
        criteria to narrow your results. The maximum number of returned results is 300.
        Optional parameters: customer_account_id, email_address, first_name, last_name,
    company_name, custom_field_1, custom_field_2, verified, order, include_intent, page,
    results_per_page"""
        return self._http(
            'GET',
            'Account/List',
            parameters if parameters is not None else {}
        )

    def createAccount(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new customer account and associate it with a brand. The initial user will be
        created based on the information and e-mail address provided.
        Required parameters: first_name, last_name, email_address, country, locale, timezone_id
        Optional parameters: company_name, cc_email_address, phone_number_country_code,
    phone_number, address, address_2, unit, unit_type, city, state, zip_code, tax_id,
    tax_exempt, tax_exempt_reason, custom_field_1, custom_field_2, password,
    skip_notification"""
        return self._http(
            'POST',
            'Account/Create',
            parameters if parameters is not None else {}
        )

    def updateAccount(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update information on an existing customers account.
        Required parameters: customer_account_id
        Optional parameters: company_name, first_name, last_name, cc_email_address,
    phone_number_country_code, phone_number, address, address_2, unit, unit_type, city,
    state, zip_code, country, locale, timezone_id, tax_id, tax_exempt,
    tax_exempt_reason, custom_field_1, custom_field_2"""
        return self._http(
            'PATCH',
            'Account/Update',
            parameters if parameters is not None else {}
        )

    def suspendAccount(self, customer_account_id: Any) -> Any:
        """Suspend a customers account.
        Required parameters: customer_account_id"""
        return self._http(
            'PATCH',
            'Account/Suspend',
            {'customer_account_id': customer_account_id}
        )

    def deleteAccount(self, customer_account_id: Any) -> Any:
        """Delete a customers account.
        Required parameters: customer_account_id"""
        return self._http(
            'DELETE',
            'Account/Delete',
            {'customer_account_id': customer_account_id}
        )

    def restoreAccount(self, customer_account_id: Any) -> Any:
        """Restore a customer account from suspended or deleted.
        Required parameters: customer_account_id"""
        return self._http(
            'PATCH',
            'Account/Restore',
            {'customer_account_id': customer_account_id}
        )

    def listUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all users for a brand using the search criteria below. Max results 300.
        Optional parameters: user_id, customer_account_id, email_address, username,
    access_level, IAM_policy_id, custom_field_1, custom_field_2, verified"""
        return self._http(
            'GET',
            'User/List',
            parameters if parameters is not None else {}
        )

    def createUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new user connected to a customer account.
        Required parameters: customer_account_id, first_name, last_name, email_address,
    access_level, IAM_policy_id, locale, timezone_id, send_new_user_email
        Optional parameters: password, custom_field_1, custom_field_2, avatar_uri"""
        return self._http(
            'POST',
            'User/Create',
            parameters if parameters is not None else {}
        )

    def updateUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing user profile. Only provide the parameters you wish to update.
        Required parameters: user_id, access_level, IAM_policy_id
        Optional parameters: first_name, last_name, email_address, password, custom_field_1,
    custom_field_2, avatar_uri, locale, timezone_id, twoFactorEnabled"""
        return self._http(
            'PATCH',
            'User/Update',
            parameters if parameters is not None else {}
        )

    def suspendUser(self, user_id: Any) -> Any:
        """Suspend a user and place the 'user_id' in suspended status.
        Required parameters: user_id"""
        return self._http(
            'PATCH',
            'User/Suspend',
            {'user_id': user_id}
        )

    def deleteUser(self, user_id: Any) -> Any:
        """Delete a specific user or 'user_id'.
        Required parameters: user_id"""
        return self._http(
            'DELETE',
            'User/Delete',
            {'user_id': user_id}
        )

    def restoreUser(self, user_id: Any) -> Any:
        """Restore a user from suspended or deleted.
        Required parameters: user_id"""
        return self._http(
            'PATCH',
            'User/Restore',
            {'user_id': user_id}
        )

    def authenticateUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Authenticate a user as part of a sign in process.
        Optional parameters: email_address, username, password, override_password_requirement,
    ip_address, url, temporary_token"""
        return self._http(
            'POST',
            'User/Authenticate',
            parameters if parameters is not None else {}
        )

    def _2FARequestUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """The 2FARequest service sends a two-factor authentication (2FA) verification code to the
        user through the specified channel: SMS, or email. Note: SMS verification requests may
        incur additional fees. When using this service to verify an email address
        (verification_type = 'email'), and the provided email matches a customer account's email
        address, the customer account will automatically be marked as verified.
        Required parameters: verification_user_id, verification_method
        Optional parameters: verification_email_address, verification_number_country_code,
    verification_number, twoFactorEnabled"""
        return self._http(
            'POST',
            'User/2FARequest',
            parameters if parameters is not None else {}
        )

    def _2FAVerifyUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Verify a users email address or phone number using the verification code sent via the
        'User/2FARequest' service. If verification is successful the users details will be
        returned with the 'authenticated' namespace set to 'Y'.
        Required parameters: verification_user_id, verification_code, verification_method
        Optional parameters: force_verification"""
        return self._http(
            'POST',
            'User/2FAVerify',
            parameters if parameters is not None else {}
        )

    def createIntentAccount(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Intent customer account creation creates a temporary customer account for real-time
        signup flows, allowing payment method setup before the customer fully commits. Intent
        accounts suppress new-account notifications at creation time, can be reused if the
        customer already exists (pre_existing=Y), are restricted to PayMethod and Subscription
        workflows, and are automatically converted to a live customer account when a
        subscription is successfully created. Any intent account that is not converted within 24
        hours is automatically cleaned up.
        Required parameters: first_name, last_name, email_address, country, locale, timezone_id
        Optional parameters: company_name, cc_email_address, phone_number_country_code,
    phone_number, address, address_2, unit, unit_type, city, state, zip_code, tax_id,
    tax_exempt, tax_exempt_reason, custom_field_1, custom_field_2, password"""
        return self._http(
            'POST',
            'Account/CreateIntent',
            parameters if parameters is not None else {}
        )

    def listNote(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List notes connected to an account, subscription, or invoice.
        Optional parameters: note_id, customer_account_id, subscription_id, invoice_id"""
        return self._http(
            'GET',
            'Note/List',
            parameters if parameters is not None else {}
        )

    def createNote(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Notes allow you to store short messages (or notes) on the stack and connect them with a
        customer account, invoice, or subscription for easy cross referencing. <br><br>If you
        have formatted data to store consider using one of 'custom_field_1' or 'custom_field_2',
        both of which are available on subscriptions, accounts, and invoices.
        Required parameters: subject, contents
        Optional parameters: customer_account_id, subscription_id, invoice_id"""
        return self._http(
            'POST',
            'Note/Create',
            parameters if parameters is not None else {}
        )

    def deleteNote(self, note_id: Any) -> Any:
        """Delete an existing note.
        Required parameters: note_id"""
        return self._http(
            'DELETE',
            'Note/Delete',
            {'note_id': note_id}
        )

    def passwdResetUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """This service will send a temporary password good for one hour to the users e-mail
        address.
        Optional parameters: email_address, username"""
        return self._http(
            'POST',
            'User/PasswdReset',
            parameters if parameters is not None else {}
        )

    def createTokenUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Generate a short-lived authentication token (magic link) for seamless access to the
        'User/Authenticate' service, eliminating the need for username and password entry. This
        token also generates a temporary magic link for automated login to the account panel.
        This is ideal for scenarios where a customer is already logged into your application and
        you want to provide a direct link to the account panel for account management,
        streamlining their experience.
        Required parameters: customer_account_id, user_id
        Optional parameters: expiration, redirect"""
        return self._http(
            'POST',
            'User/CreateToken',
            parameters if parameters is not None else {}
        )

    def oAuthAuthenticateUser(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Creates a link allowing an end-user to sign in or create a new account with a third
        party identity service. Currently, Facebook and Google are supported identity providers.
        Upon successful authentication the end-user will be redirected to your 'redirect_uri'
        with a 'temporary_token' appended to the url. You can call the 'User/Authenticate'
        service with the 'temporary_token' to retreive the users account details.
        Required parameters: identity_service, redirect_uri, failure_uri, create_if_not_exists"""
        return self._http(
            'POST',
            'User/OAuthAuthenticate',
            parameters if parameters is not None else {}
        )

    def listBrand(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List all of the brands connected to your RecurringStack™ account. Depending on your
        subscription, one RecurringStack™ account can support up to ten different brands.
        Optional parameters: search_brand_id"""
        return self._http(
            'GET',
            'Brand/List',
            parameters if parameters is not None else {}
        )

    def createBrand(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new brand or company.
        Required parameters: name, description, custom_domain, logo_url
        Optional parameters: website_url, website_login_url, support_email, support_link,
    support_phone, terms_url, privacy_url, social_media_facebook, social_media_twitter,
    social_media_youtube, social_media_instagram, customization_options,
    allowed_redirect_domains"""
        return self._http(
            'POST',
            'Brand/Create',
            parameters if parameters is not None else {}
        )

    def updateBrand(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Update an existing brand. Only pass the parameters you wish to update.
        Required parameters: update_brand_id
        Optional parameters: name, description, custom_domain, logo_url, website_url,
    website_login_url, support_email, support_link, support_phone, terms_url,
    privacy_url, social_media_facebook, social_media_twitter, social_media_youtube,
    social_media_instagram, customization_options, allowed_redirect_domains"""
        return self._http(
            'PATCH',
            'Brand/Update',
            parameters if parameters is not None else {}
        )

    def deleteBrand(self, delete_brand_id: Any) -> Any:
        """Delete an existing brand.     This operation is currently not reversable. If you have
        customers with subscriptions on the brand their subscriptions will no longer be billed
        and the brand_id can no longer be used for authentication with the API.
        Required parameters: delete_brand_id"""
        return self._http(
            'DELETE',
            'Brand/Delete',
            {'delete_brand_id': delete_brand_id}
        )

    def listKey(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List one or more API keys or search for API keys using one or more of the parameters.
        Optional parameters: name, connected_brand_id"""
        return self._http(
            'GET',
            'Key/List',
            parameters if parameters is not None else {}
        )

    def createKey(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new API key and associate it with one or more brands.
        Required parameters: name, brands"""
        return self._http(
            'POST',
            'Key/Create',
            parameters if parameters is not None else {}
        )

    def updateKey(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """You can utilize this service to update the name or brands associated with an API key.
        Required parameters: api_key_id, name, brands"""
        return self._http(
            'PATCH',
            'Key/Update',
            parameters if parameters is not None else {}
        )

    def deleteKey(self, api_key_id: Any) -> Any:
        """Use this service to delete an existing API key.
        Required parameters: api_key_id"""
        return self._http(
            'DELETE',
            'Key/Delete',
            {'api_key_id': api_key_id}
        )

    def restoreKey(self, api_key_id: Any) -> Any:
        """Restore a previously deleted API key.
        Required parameters: api_key_id"""
        return self._http(
            'PATCH',
            'Key/Restore',
            {'api_key_id': api_key_id}
        )

    def listIAMPolicy(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """List one or more Identity and Access Management (IAM) policies.
        Optional parameters: IAM_policy_id"""
        return self._http(
            'GET',
            'IAMPolicy/List',
            parameters if parameters is not None else {}
        )

    def createIAMPolicy(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new IAM Policy
        Required parameters: name, description"""
        return self._http(
            'POST',
            'IAMPolicy/Create',
            parameters if parameters is not None else {}
        )

    def updateIAMPolicy(self, IAM_policy_id: Any) -> Any:
        """Update an existing IAM Policy
        Required parameters: IAM_policy_id"""
        return self._http(
            'PATCH',
            'IAMPolicy/Update',
            {'IAM_policy_id': IAM_policy_id}
        )

    def deleteIAMPolicy(self, IAM_policy_id: Any) -> Any:
        """Delete an existing IAM Policy
        Required parameters: IAM_policy_id"""
        return self._http(
            'DELETE',
            'IAMPolicy/Delete',
            {'IAM_policy_id': IAM_policy_id}
        )

    def restoreIAMPolicy(self, IAM_policy_id: Any) -> Any:
        """Restore a IAM Policy from deleted.
        Required parameters: IAM_policy_id"""
        return self._http(
            'PATCH',
            'IAMPolicy/Restore',
            {'IAM_policy_id': IAM_policy_id}
        )

    def listReports(self, report_id: Any) -> Any:
        """List or retreive an existing report
        Required parameters: report_id"""
        return self._http(
            'GET',
            'Reports/List',
            {'report_id': report_id}
        )

    def createReports(self, parameters: Optional[Mapping[str, Any]] = None) -> Any:
        """Create a new report
        Required parameters: report_type, customer_account_id, start_date, end_date
        Optional parameters: report_name, force_refresh"""
        return self._http(
            'POST',
            'Reports/Create',
            parameters if parameters is not None else {}
        )

    def deleteReports(self, report_id: Any) -> Any:
        """Delete a report
        Required parameters: report_id"""
        return self._http(
            'DELETE',
            'Reports/Delete',
            {'report_id': report_id}
        )
