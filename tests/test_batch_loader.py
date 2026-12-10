from ingestion.batch_loader import batch_loading

file_metadata ={
    "sbi_fair_practice_lending_code" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "fair_practices"},
    "sbi_loan_terms" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions"}
}

sbi_docs = batch_loading(r"data\raw\sbi", file_metadata= file_metadata)

print(f"length of the docs {len(sbi_docs)}\n")

print(f"metadata: \n {sbi_docs[0].metadata}")
    
