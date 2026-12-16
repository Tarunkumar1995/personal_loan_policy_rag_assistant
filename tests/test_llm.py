from generation.llm import load_llm
from conversation.chat_history import get_messages, add_messages
from conversation.question_rewriter import rewrite_question


llm = load_llm()
add_messages("sbi", "user", "What is the processing fee?")
add_messages("sbi", "assistant", "1.5% plus applicable taxes.")
add_messages("sbi", "user", "What about its minimum age?")

add_messages("axis", "user", "What is the processing fee?")

history = get_messages("axis")

rewritten_query = rewrite_question("What's minimum age", history, llm)

print("Rewritten query:", rewritten_query)

print(get_messages("axis"))