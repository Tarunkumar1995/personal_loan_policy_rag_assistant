
def prepare_context(docs, max_chars =6000):

    if not docs:
        return ""

    parts =[]
    total =0

    for i, doc in enumerate(docs,start=1):
        text = doc.page_content.strip()

        block =(
             f"Source {i}\n"
             f"Lender: {doc.metadata.get('lender', 'unknown')}\n"
             f"file name: {doc.metadata.get('file_name', 'unknown')}\n"
             f"Page: {doc.metadata.get('page_number','unknown')}\n"
             f"Content: {text}"
        )

        if total + len(block) > max_chars:
            break

        parts.append(block)
        total +=len(block)

    return "\n\n--\n\n".join(parts)


def extract_sources(docs):

    sources =[]

    for doc in docs:
        source = {
            "lender" : doc.metadata.get("lender", "Unknown"),
            "file_name" : doc.metadata.get("file_name", "Unknown"),
            "page_number": doc.metadata.get("page_number")
        }

        if source not in sources:
           sources.append(source)

    return sources