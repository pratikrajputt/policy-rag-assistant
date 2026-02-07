from src.loader import load_documents
from src.chunking import chunk_documents
from src.embeddings import create_vector_store
from src.retriever import get_retriever
from src.prompts import get_improved_prompt
from src.rag_pipeline import run_rag

def main():

    print("Loading documents...")
    docs = load_documents("data")

    print("Chunking...")
    chunks = chunk_documents(docs)

    print("Creating vector DB...")
    vectorstore = create_vector_store(chunks)

    retriever = get_retriever(vectorstore)

    prompt = get_improved_prompt()

    while True:
        query = input("\nAsk question (or 'exit'): ")

        if query == "exit":
            break

        response, sources = run_rag(query, retriever, prompt)

        print("\nResponse:\n", response)

        print("\nSources:")
        for s in sources:
            print("-", s.metadata)

if __name__ == "__main__":
    main()
