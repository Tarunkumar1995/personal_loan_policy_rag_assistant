from ingestion.unified_doc_loader import load_document
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


def batch_loading(folder_path, file_metadata =None):

    path = Path(folder_path)

    if not path.exists():
        raise FileNotFoundError(f"Path doesn't exists {path}")

    if not path.is_dir():
        raise ValueError(f"{path} is not a directory")
    
    if file_metadata is None:
        file_metadata = {}

    if not isinstance(file_metadata, dict):
        raise ValueError(f"{file_metadata} shoukd be instance type")

    logger.info("Batch loading started %s", path.name)

    files = sorted(path.rglob("*"))
    skipped_files =0
    successful_files = 0
    failed_files = 0
    all_docs = []

    for file in files:
  
        if not file.is_file:
            continue

        if file.suffix.lower() not in [".pdf", ".txt", ".docx"]:
            #  raise ValueError(f"Unsupported file: {file.name}")
            logger.warning(f"Skipping Unsupported file: {file}")
            skipped_files += 1
            continue

        try :
             
            documents = load_document(file, custom_metadata= file_metadata.get(file.stem))
            all_docs.extend(documents)
            successful_files +=1

        except Exception as e:
            logger.exception(f"Could not load {file.name}")
            failed_files +=1
            continue

    logger.info(
                "Batch loading completed | Successful: %d | Skipped: %d | Failed: %d | Documents: %d",
               successful_files,
               skipped_files,
               failed_files,
               len(all_docs) )

    return all_docs

        

