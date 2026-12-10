from ingestion.unified_doc_loader import load_document
from pathlib import Path

def batch_loading(folder_path, custom_metadata =None):

    #path
    path = Path(folder_path)

    if not path.exists():
        raise FileNotFoundError(f"Path doesn't exists {path}")

    if not path.is_dir():
        raise ValueError(f"{path} is not a directory")

    all_docs = []

    for file in path.iterdir():

        if file.suffix.lower() not in [".pdf", ".txt", ".docx"]:
             raise ValueError(f"Unsupported file: {file.name}")

        try :

            documents = load_document(file)

            all_docs.extend(documents)

        except Exception as e:
            raise RuntimeError(f"Could not load {file.name}") from e

    return all_docs

        

