
from hindsight_client import Hindsight
from memory.memory_config import (
    HINDSIGHT_API_URL,
    HINDSIGHT_API_KEY
)

# Connect to Hindsight
client = Hindsight(
    base_url=HINDSIGHT_API_URL,
    api_key=HINDSIGHT_API_KEY
)


# Create a separate memory bank for each customer
def create_customer_bank(customer_id):
    bank_id = f"customer-{customer_id}"

    client.create_bank(
        bank_id=bank_id,
        name=f"Customer {customer_id}"
    )

    return bank_id


# RETAIN: Save customer conversation
def save_memory(customer_id, message, answer):
    bank_id = f"customer-{customer_id}"

    content = f"""
    Customer: {message}
    Support Assistant: {answer}
    """

    result = client.retain(
        bank_id=bank_id,
        content=content,
        context="Customer support conversation"
    )

    return result


# RECALL: Retrieve previous conversations
def get_memory(customer_id, question):
    bank_id = f"customer-{customer_id}"

    result = client.recall(
        bank_id=bank_id,
        query=question
    )

    memories = []

    for item in result.results:
        memories.append(item.text)

    return memories


# REFLECT: Understand customer history
def reflect_memory(customer_id, question):
    bank_id = f"customer-{customer_id}"

    result = client.reflect(
        bank_id=bank_id,
        query=question
    )

    return result.text
