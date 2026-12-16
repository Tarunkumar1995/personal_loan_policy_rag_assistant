from generation.llm import load_llm
def rewrite_question(question, chat_history, llm):

    if not chat_history:
        return question

    history = []

    for message in chat_history:
        role = message["role"]
        content = message["content"]

        history.append(f"{role}: {content}")
    history = "\n".join(history)

    prompt = f"""
            You are a question rewriting assistant.

            Conversation history:
               {history}

            Current question:  
               {question}

        Rewrite the current question as a standalone question
        using the conversation history.

        Rules:
          - Preserve the correct lender.
          - Resolve pronouns using the latest relevant context.
          - Do not answer the question.
          - Do not invent information.
          - If the question is already standalone, keep it unchanged.

        Return only the rewritten question.
        """  
    response = llm.invoke(prompt)
   
    return get_text(response).strip()


def get_text(response):
    content = response.content

    if isinstance(content, str):
        return content

    return "\n".join(b["text"] for b in content if b.get("type") == "text")

# llm  = load_llm()
# history = [
#     {"role": "user", "content": "What is the processing fee for an SBI personal loan?"},
#     {"role": "assistant", "content": "It is 1.50% of the loan amount, minimum Rs 1,000."},
# ]
# content = rewrite_question("What about Axis?", chat_history=history, llm=llm)

# print(content)