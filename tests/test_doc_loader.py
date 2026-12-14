from ingestion.unified_doc_loader import load_document
from ingestion.batch_loader import batch_loading

# sbi_doc = load_document(r"data\raw\sbi\sbi_loan_terms.pdf", custom_metadata={
#     "lender" : "sbi", "document_category" : "personal_loan", "document_type" :"terms_and_conditions"
# })

# axis_doc = load_document(r"data\raw\axis\axis_loan_terms.pdf")
bajaj_docs = batch_loading("data/raw/bajaj")

print("Total loaded documents:", len(bajaj_docs))



for doc in bajaj_docs:
    if doc.metadata.get("file_name") == "bajaj_finance_loan_terms.pdf":
        print({
            "file_name": doc.metadata.get("file_name"),
            "lender": doc.metadata.get("lender"),
            "document_type": doc.metadata.get("document_type"),
            "page": doc.metadata.get("page")
        })



