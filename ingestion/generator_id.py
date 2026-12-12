from pathlib import Path

def generator_chunks_ids(chunks):

    ids =[]
    counts ={}
    for chunk in chunks:
       name = Path(chunk.metadata["source"]).stem
       page  = chunk.metadata.get("page_number",1)

       key = f"{name}_p{page}"
       counts[key] = counts.get(key, 0) + 1

       chunk_id = f"{key}_c{counts[key]}"

       ids.append(chunk_id)
       
    return ids