from ingestion.unified_doc_loader import load_document
from ingestion.batch_loader import batch_loading

sbi_doc = load_document(r"data\raw\sbi\sbi_loan_terms.pdf", custom_metadata={
    "lender" : "sbi", "document_category" : "eligibility"
})

axis_doc = load_document(r"data\raw\axis\axis_loan_terms.pdf")
bajaj_doc = load_document(r"data\raw\bajaj\bajaj_finance_loan_terms.pdf")

# print(sbi_doc[0].page_content)
# print(sbi_doc[0].metadata)

print(axis_doc[0].page_content)
print(axis_doc[0].metadata)


