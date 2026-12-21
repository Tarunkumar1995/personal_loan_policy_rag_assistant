from ingestion.unified_doc_loader import load_document
from ingestion.batch_loader import batch_loading
from config.logging_config import setup_logging

setup_logging()


sbi_doc = load_document(r"data\raw\sbi\sbi_loan_terms.pdf", custom_metadata={
    "lender" : "sbi", "document_category" : "personal_loan", "document_type" :"terms_and_conditions"
})

print("Dcoument Loaded", len(sbi_doc))
print("metadata", sbi_doc[0].metadata)
print("page content", sbi_doc[0].page_content[:200])



# axis_doc = load_document(r"data\raw\axis\axis_loan_terms.pdf")
# bajaj_docs = batch_loading("data/raw/bajaj")

# print("Total loaded documents:", len(bajaj_docs))



# for doc in bajaj_docs:
#     if doc.metadata.get("file_name") == "bajaj_finance_loan_terms.pdf":
#         print({
#             "file_name": doc.metadata.get("file_name"),
#             "lender": doc.metadata.get("lender"),
#             "document_type": doc.metadata.get("document_type"),
#             "page": doc.metadata.get("page")
#         })



