import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader

def load_documents(data_path="data"):
    loader = DirectoryLoader(
        data_path,
        glob="**/*.md",
        loader_cls=TextLoader
    )
    documents = loader.load()
    return documents
