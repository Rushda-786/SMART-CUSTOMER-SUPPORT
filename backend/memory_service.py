import aiohttp

from memory.memory_manager import (
    setup_customer as setup_customer_hindsight,
    remember_conversation as remember_conversation_hindsight,
    retrieve_conversation as retrieve_conversation_hindsight,
    understand_customer as understand_customer_hindsight,
)

from memory.hindsight_service import client

_initialized_customers = set()


def ensure_customer(customer_id):
    if customer_id in _initialized_customers:
        return

    bank_id = f"customer-{customer_id}"

    try:
        client.get_bank_config(bank_id)

    except aiohttp.ClientResponseError as error:
        if error.status != 404:
            raise

        setup_customer_hindsight(customer_id)

    _initialized_customers.add(customer_id)


def retrieve_conversation(customer_id, question):
    ensure_customer(customer_id)

    memories = retrieve_conversation_hindsight(
        customer_id, question
    )

    return "\n".join(memories) if memories else ""


def remember_conversation(customer_id, message, answer):
    ensure_customer(customer_id)

    return remember_conversation_hindsight(
        customer_id, message, answer
    )


def understand_customer_history(customer_id, question):
    ensure_customer(customer_id)

    return understand_customer_hindsight(
        customer_id, question
    )