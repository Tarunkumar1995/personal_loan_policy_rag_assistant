
from database.chat_history import add_messages, get_messages, delete_messages

session_id = "test-session-001"

# 1. Insert user message
user_id = add_messages(
    session_id,
    "user",
    "What is the SBI personal loan processing fee?"
)

# 2. Insert assistant response
assistant_id = add_messages(
    session_id,
    "assistant",
    "The SBI processing fee is 1.50% of the loan amount plus applicable taxes."
)

print("Inserted message IDs:", user_id, assistant_id)

# 3. Retrieve conversation history
history = get_messages(session_id)

print("\nRetrieved conversation:")

for message in history:
    print(message)

# 4. Retrieve only the latest message
print("\nLatest message:")
print(get_messages(session_id, last_n=1))
