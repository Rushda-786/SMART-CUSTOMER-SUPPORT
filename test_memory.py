
from memory.memory_manager import (
    setup_customer,
    remember_conversation,
    retrieve_conversation,
    understand_customer
)

customer_id = "demo001"

# STEP 1: Create the customer memory bank
bank = setup_customer(customer_id)
print("Customer bank:", bank)

# STEP 2: RETAIN - Save a conversation
remember_conversation(
    customer_id,
    "My laptop battery drains quickly",
    "Try reducing screen brightness and checking background apps."
)

print("Conversation saved successfully!")

# STEP 3: RECALL - Retrieve previous information
memory = retrieve_conversation(
    customer_id,
    "What problem did I report earlier?"
)

print("\nRetrieved memories:")
print(memory)

# STEP 4: REFLECT - Understand customer history
insight = understand_customer(
    customer_id,
    "What should I know about this customer?"
)

print("\nCustomer reflection:")
print(insight)

bank = setup_customer(customer_id)
print("Customer bank:", bank)
