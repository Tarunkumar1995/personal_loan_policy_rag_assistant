from ingestion.unified_doc_loader import load_document
from pathlib import Path

def batch_loading(folder_path, file_metadata =None):

    path = Path(folder_path)

    if not path.exists():
        raise FileNotFoundError(f"Path doesn't exists {path}")

    if not path.is_dir():
        raise ValueError(f"{path} is not a directory")
    
    file_metadata = file_metadata or {}
    all_docs = []

    for file in path.rglob("*"):

        if file.is_dir():
            continue

        if file.suffix.lower() not in [".pdf", ".txt", ".docx"]:
            #  raise ValueError(f"Unsupported file: {file.name}")
            print((f"Skipping Unsupported file: {file.name}"))
            continue

        try :
             
            documents = load_document(file,file_metadata.get(file.stem))

            all_docs.extend(documents)

        except Exception as e:
            raise RuntimeError(f"Could not load {file.name}") from e

    return all_docs

        

