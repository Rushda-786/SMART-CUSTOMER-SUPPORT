
# Temporary customer memory for testing

customer_memories = {}


def retrieve_conversation(customer_id, question):
    """Retrieve previous conversations for this customer."""

    return customer_memories.get(customer_id, "")


def remember_conversation(customer_id, message, answer):
    """Save the latest conversation for this customer."""

    if customer_id not in customer_memories:
        customer_memories[customer_id] = ""

    customer_memories[customer_id] += (
        f"\nCustomer: {message}\n"
        f"Assistant: {answer}\n"
    )
