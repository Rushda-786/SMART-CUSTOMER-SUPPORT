
from memory.hindsight_service import (
    create_customer_bank,
    save_memory,
    get_memory,
    reflect_memory
)


# Create customer memory
def setup_customer(customer_id):
    return create_customer_bank(customer_id)


# Save customer conversation
def remember_conversation(
    customer_id,
    message,
    answer
):
    return save_memory(
        customer_id,
        message,
        answer
    )


# Retrieve previous conversation
def retrieve_conversation(
    customer_id,
    question
):
    return get_memory(
        customer_id,
        question
    )


# Understand customer history
def understand_customer(
    customer_id,
    question
):
    return reflect_memory(
        customer_id,
        question
    )
