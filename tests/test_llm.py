from generation.llm import load_llm
from generation.prompt_template import prompt
# llm = load_llm()

# response = llm.invoke("What is personal loan ?")

# print(response.content)


formatted_prompt = prompt.invoke({
    "context": """
    Lender: SBI
    Source: sbi_loan_terms.pdf
    Page: 2

    Processing fee is 1.50% of the loan amount.
    """,
    "question": "What is the minimum age for an SBI personal loan?"
})

print(formatted_prompt)