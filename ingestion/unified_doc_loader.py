from pathlib import Path
from langchain_community.document_loaders import TextLoader, PyPDFLoader, Docx2txtLoader

def load_document(path, custom_metadata =None):

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"{path} doesn't exists")

    if not path.is_file():
        raise ValueError(f"{path} is not a file")

    extension = path.suffix.lower()

    if extension == ".pdf":
        documents = PyPDFLoader(str(path)).load()

    elif extension == ".txt":
        documents = TextLoader(str(path)).load()

    elif extension == ".docx":
        documents = Docx2txtLoader(str(path)).load()

    else:
        raise ValueError(f"{path}  unsupported file format")
    
    extra_metadata = validate_custom_metadata(custom_metadata)

    cleaned =[]

    for doc in documents:
        
        text = doc.page_content.strip()

        if not text:
            continue

        doc.page_content = text

        doc.metadata.update(extra_metadata)

        doc.metadata.update({
            "file_name" : path.name,
            "file_type" : extension.lstrip(".")
             
        })

        if extension == ".pdf":
            doc.metadata["page_number"] = doc.metadata.get("page",0) + 1

        cleaned.append(doc)

    return documents

system_metadata ={
    "source", "file_name","file_type", "page_number", "page"
}

def validate_custom_metadata(metadata):

    if metadata is None:
        return {}

    if not isinstance(metadata, dict):
       raise TypeError("Custom metadata must be a dictionary")

    conflicting_fields = system_metadata.intersection(metadata.keys())

    if conflicting_fields:
          raise ValueError(
            f"Cannot override system metadata: {conflicting_fields}"
        )

    return metadata

      

    
