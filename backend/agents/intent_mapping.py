# Banking77 intent -> project agent mapping

INTENT_TO_AGENT = {

    # =========================
    # FAQ / GENERAL INFORMATION
    # =========================

    "age_limit": "faq",
    "atm_support": "faq",
    "country_support": "faq",
    "exchange_rate": "faq",
    "fiat_currency_support": "faq",
    "visa_or_mastercard": "faq",
    "why_verify_identity": "faq",
    "verify_my_identity": "faq",
    "unable_to_verify_identity": "faq",
    "verify_source_of_funds": "faq",
    "receiving_money": "faq",
    "transfer_timing": "faq",
    "transfer_into_account": "faq",
    "supported_cards_and_currencies": "faq",
    "apple_pay_or_google_pay": "faq",

    # Password / account information
    "passcode_forgotten": "technical",
    "edit_personal_details": "faq",
    "terminate_account": "faq",

    # =========================
    # ORDER / DELIVERY
    # =========================

    "card_arrival": "order",
    "card_delivery_estimate": "order",
    "get_physical_card": "order",
    "order_physical_card": "order",
    "getting_spare_card": "order",

    # =========================
    # BILLING / PAYMENT
    # =========================

    "card_payment_fee_charged": "billing",
    "card_payment_not_recognised": "billing",
    "card_payment_wrong_exchange_rate": "billing",
    "cash_withdrawal_charge": "billing",
    "cash_withdrawal_not_recognised": "billing",
    "declined_card_payment": "billing",
    "declined_cash_withdrawal": "billing",
    "pending_card_payment": "billing",
    "pending_cash_withdrawal": "billing",
    "pending_top_up": "billing",
    "top_up_by_bank_transfer_charge": "billing",
    "top_up_by_card_charge": "billing",
    "top_up_by_cash_or_cheque": "billing",
    "top_up_failed": "billing",
    "top_up_limits": "billing",
    "top_up_reverted": "billing",
    "topping_up_by_card": "billing",
    "transaction_charged_twice": "billing",
    "transfer_fee_charged": "billing",
    "transfer_not_received_by_recipient": "billing",
    "failed_transfer": "billing",
    "pending_transfer": "billing",
    "declined_transfer": "billing",
    "cancel_transfer": "billing",
    "beneficiary_not_allowed": "billing",
    "balance_not_updated_after_bank_transfer": "billing",
    "balance_not_updated_after_cheque_or_cash_deposit": "billing",
    "extra_charge_on_statement": "billing",
    "wrong_amount_of_cash_received": "billing",
    "wrong_exchange_rate_for_cash_withdrawal": "billing",
    "exchange_charge": "billing",
    "exchange_via_app": "billing",
    "automatic_top_up": "billing",
    "verify_top_up": "billing",

    # =========================
    # COMPLAINT / REFUND
    # =========================

    "request_refund": "complaint",
    "Refund_not_showing_up": "complaint",
    "direct_debit_payment_not_recognised": "complaint",

    # =========================
    # PRODUCT / CARD
    # =========================

    "activate_my_card": "product",
    "card_about_to_expire": "product",
    "card_acceptance": "product",
    "card_linking": "product",
    "card_not_working": "product",
    "card_swallowed": "product",
    "change_pin": "product",
    "compromised_card": "product",
    "contactless_not_working": "product",
    "disposable_card_limits": "product",
    "get_disposable_virtual_card": "product",
    "getting_virtual_card": "product",
    "lost_or_stolen_card": "product",
    "lost_or_stolen_phone": "product",
    "pin_blocked": "product",
    "reverted_card_payment?": "product",
    "virtual_card_not_working": "product",
    "wrong_exchange_rate_for_cash_withdrawal": "billing",

    # =========================
    # TECHNICAL
    # =========================

    # Currently no Banking77 intent maps directly
    # to the project's technical agent.
}


def get_agent_for_intent(intent: str) -> str:
    """
    Return the project agent corresponding to a Banking77 intent.
    """

    return INTENT_TO_AGENT.get(intent, "general")