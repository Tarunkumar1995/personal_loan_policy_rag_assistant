

def extract_lender_filter(query):
    lenders = {
        "sbi": ["sbi", "state bank of india"],
        "axis": ["axis bank", "axis"],
        "bajaj": ["bajaj finance", "bajaj"]
    }
    
    q = query.lower()

    matches =[]
    for lender, keywords in lenders.items():
       if any(keyword  in q for keyword in keywords):
           matches.append(lender)

    if not matches:
        return None

    return {"lender" :matches}

def build_chroma_filter(query):

    filters = [
        {"document_type": "terms_and_conditions"}
    ]

    lender_filter = extract_lender_filter(query=query)  ## lender_filter = {"lender" : "sbi"}

    if lender_filter:

        lenders = lender_filter["lender"] 

        if isinstance(lenders, str):
            filters.append({"lender": lenders})

        else:
            filters.append({"lender":{"$in":lenders}})

    if len(filters) ==1:
        return filters[0]

    return {"$and" : filters}
