import os
import time
from pathlib import Path
from typing import List, Dict
import json

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from tqdm import tqdm

KNOWLEDGE_BASE_DIR = Path("knowledge_base")
CHROMA_DB_DIR = Path("chroma_db")
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def load_documents(kb_dir: Path) -> List[Document]:
    """Load all documents from knowledge base"""
    documents = []

    print(f"Loading documents from {kb_dir}")

    md_files = [f for f in kb_dir.glob("*.md") if f.name != "README.md"]

    for file_path in tqdm(md_files, desc="Loading files"):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        doc = Document(
            page_content=content,
            metadata={
                "source": str(file_path.name),
                "file_path": str(file_path),
                "title": extract_title(content)
            }
        )
        documents.append(doc)

    print(f"Loaded {len(documents)} documents")
    return documents


def extract_title(content: str) -> str:
    """Extract title from markdown content (first # heading)"""
    lines = content.split('\n')
    for line in lines:
        if line.startswith('# '):
            return line[2:].strip()
    return "Unknown"


def split_documents(documents: List[Document]) -> List[Document]:
    """Split documents into chunks"""
    print("\nSplitting documents into chunks...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []
    for doc in tqdm(documents, desc="Splitting"):
        doc_chunks = text_splitter.split_documents([doc])

        # Add chunk index to metadata
        for i, chunk in enumerate(doc_chunks):
            chunk.metadata["chunk_index"] = i
            chunk.metadata["total_chunks"] = len(doc_chunks)

        chunks.extend(doc_chunks)

    print(f"Created {len(chunks)} chunks from {len(documents)} documents")
    return chunks


def create_vector_store(chunks: List[Document], db_dir: Path) -> Chroma:
    """Create ChromaDB vector store with embeddings"""
    print(f"\nCreating embeddings using {EMBEDDING_MODEL}")
    print("This may take a few minutes...")

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )

    if db_dir.exists():
        import shutil
        shutil.rmtree(db_dir)

    db_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(db_dir),
        collection_name="nexus_chronicles"
    )

    vectorstore.persist()

    elapsed_time = time.time() - start_time

    print(f"\nVector store created successfully!")
    print(f"Time taken: {elapsed_time:.2f} seconds ({elapsed_time/60:.2f} minutes)")
    print(f"Indexed {len(chunks)} chunks")
    print(f"Database saved to: {db_dir}")

    return vectorstore


def save_index_metadata(chunks: List[Document], db_dir: Path, elapsed_time: float):
    """Save metadata about the index"""
    metadata = {
        "embedding_model": EMBEDDING_MODEL,
        "embedding_dimension": 384,  # paraphrase-multilingual-MiniLM-L12-v2
        "chunk_size": CHUNK_SIZE,
        "chunk_overlap": CHUNK_OVERLAP,
        "total_chunks": len(chunks),
        "total_documents": len(set(c.metadata["source"] for c in chunks)),
        "indexing_time_seconds": elapsed_time,
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "sources": sorted(list(set(c.metadata["source"] for c in chunks)))
    }

    metadata_path = db_dir / "index_metadata.json"
    with open(metadata_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    print(f"\nMetadata saved to: {metadata_path}")
    return metadata


def test_search(vectorstore: Chroma, queries: List[str]):
    """Test the vector store with sample queries"""
    print("\n" + "="*70)
    print("Testing Search Functionality")
    print("="*70)

    for query in queries:
        print(f"\nQuery: '{query}'")
        print("-" * 70)

        results = vectorstore.similarity_search(query, k=3)

        for i, doc in enumerate(results, 1):
            print(f"\n[Result {i}] Source: {doc.metadata['source']}")
            print(f"Title: {doc.metadata['title']}")
            print(f"Chunk {doc.metadata['chunk_index']+1}/{doc.metadata['total_chunks']}")
            print(f"Content preview: {doc.page_content[:200]}...")
            print()


def main():
    """Main execution"""
    print("="*70)
    print("Building Vector Index for Nexus Chronicles Knowledge Base")
    print("="*70)

    documents = load_documents(KNOWLEDGE_BASE_DIR)

    chunks = split_documents(documents)

    start_time = time.time()
    vectorstore = create_vector_store(chunks, CHROMA_DB_DIR)
    elapsed_time = time.time() - start_time

    metadata = save_index_metadata(chunks, CHROMA_DB_DIR, elapsed_time)

    test_queries = [
        "Who is Ferrum Sentinel?",
        "Кто такой Железный страж?",
        "What are Prime Crystals?",
        "Что такое Прайм Кристаллы?",
        "Что за организация Стражи Нексуса?",
        "Где находится Цитадель?",
    ]

    test_search(vectorstore, test_queries)

    print("\n" + "="*70)
    print("Index building complete!")
    print("="*70)
    print(f"\nSummary:")
    print(f"  Documents: {metadata['total_documents']}")
    print(f"  Chunks: {metadata['total_chunks']}")
    print(f"  Model: {metadata['embedding_model']}")
    print(f"  Time: {metadata['indexing_time_seconds']:.2f}s")
    print(f"  Database: {CHROMA_DB_DIR}")


if __name__ == "__main__":
    main()
