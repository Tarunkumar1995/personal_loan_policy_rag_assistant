from ingestion.batch_loader import batch_loading
from config.logging_config import setup_logging

setup_logging()


file_metadata ={
    "sbi_fair_practice_lending_code" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "fair_practice_code", "institution_type" : "bank"},

    "sbi_loan_terms" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions",  "institution_type" : "bank"},
   
    "axis_loan_fplc" : {"lender" : "axis",  "document_category" : "personal_loan",  "document_type" : "fair_practice_code",  "institution_type" : "bank" },

    "axis_loan_terms" : {"lender" : "axis", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions", "institution_type" : "bank"},

    "bajaj_finance_fplc": {"lender" : "bajaj",  "document_category" : "personal_loan",  "document_type" : "fair_practice_code",  "institution_type" : "nbfc" },

    "bajaj_finance_loan_terms" : {"lender" : "bajaj", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions", "institution_type" : "nbfc"}

}

all_docs = batch_loading(r"data/raw" , file_metadata= file_metadata)

print("len of docs", len(all_docs))
print("metadat ", all_docs[0].metadata)


for doc in all_docs:
    if doc.metadata["lender"] == "sbi":
        print(doc.metadata)
       # print(doc.page_content[:50])