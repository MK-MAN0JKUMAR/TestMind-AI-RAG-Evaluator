from pathlib import Path
import json
from src.logger import logger

from src.evaluation_config import (
    EMBEDDING,
    CHUNKING,
)

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.vectorstores import FAISS

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
)

from langchain_experimental.text_splitter import (
    SemanticChunker,
)


INDEX_PATH = "faiss_index"

METADATA_FILE = "faiss_index/indexed_files.json"


def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING["model"]
    )


def create_chunks(documents):

    embeddings = get_embeddings()

    if CHUNKING["strategy"] == "semantic":

        splitter = SemanticChunker(
            embeddings=embeddings,
            breakpoint_threshold_type=CHUNKING["breakpoint_threshold_type"],
            breakpoint_threshold_amount=CHUNKING["breakpoint_threshold_amount"],
        )

    else:

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNKING["chunk_size"],
            chunk_overlap=CHUNKING["chunk_overlap"],
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    chunks = splitter.split_documents(
        documents
    )
    
    
    total_chunks = len(chunks)

    for index, chunk in enumerate(chunks):

        source_path = Path(
            chunk.metadata["source"]
        )

        file_name = source_path.name

        file_type = source_path.suffix.replace(
            ".",
            ""
        ).lower()
        
        page_index = chunk.metadata.get(
            "page",
            0
        )

        page = page_index + 1
        
        chunk.metadata.update(
            {
                "source": str(source_path),
                "file_name": file_name,
                "file_type": file_type,
                "page_index": page_index,
                "page": page,

                # Parent document information
                "parent_id": f"{file_name}_page_{page}",
                "parent_page": page,

                # Chunk information
                "chunk_id": f"{file_name}_{index}",
                "chunk_index": index + 1,
                "total_chunks": total_chunks,
            }
        )        
        
    return chunks


def vector_store_exists():

    return (
        Path(
            f"{INDEX_PATH}/index.faiss"
        ).exists()
        and
        Path(
            f"{INDEX_PATH}/index.pkl"
        ).exists()
    )


def load_vector_store():

    embeddings = get_embeddings()

    return FAISS.load_local(
        INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )


def create_vector_store(documents):

    chunks = create_chunks(documents)

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    vector_store.save_local(
        INDEX_PATH
    )

    return {
        "faiss": vector_store,
        "documents": chunks,
    }

def create_temp_vector_store(documents):
    """
    Create an in-memory FAISS vector store.

    Used for runtime uploaded documents.
    Nothing is written to disk.
    """

    chunks = create_chunks(documents)

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    return {
        "faiss": vector_store,
        "documents": chunks,
    }

def update_vector_store(documents):

    chunks = create_chunks(documents)

    indexed_files = set()

    metadata_path = Path(METADATA_FILE)

    if metadata_path.exists():

        with open(
                metadata_path,
                "r",
                encoding="utf-8"
        ) as file:

            indexed_files = set(
                json.load(file)
            )

    new_chunks = []
            
    for chunk in chunks:

        file_name = chunk.metadata["file_name"]

        if file_name not in indexed_files:

            new_chunks.append(
                chunk
            )        
            
    if not new_chunks:
        
        logger.info("No new files found.")

        print(
            "\nNo new files found."
        )

        return {
            "faiss": load_vector_store(),
            "documents": chunks,
        }    

    embeddings = get_embeddings()

    if vector_store_exists():

        vector_store = load_vector_store()

        vector_store.add_documents(
            new_chunks
        )

    else:

        vector_store = FAISS.from_documents(
            new_chunks,
            embeddings
        )

    vector_store.save_local(
        INDEX_PATH
    )
    logger.info("FAISS index saved.")

    indexed_files.update(

        chunk.metadata["file_name"]

        for chunk in new_chunks
    )

    with open(
            METADATA_FILE,
            "w",
            encoding="utf-8"
    ) as file:

        json.dump(
            list(indexed_files),
            file,
            indent=4
        )

    return {
        "faiss": vector_store,
        "documents": chunks,
    }